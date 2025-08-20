import json
import os
from abc import ABC, abstractmethod
from typing import List
from src.vacancy import Vacancy


class FileHandler(ABC):
    """Абстрактный класс для работы с файлами."""

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавление вакансии в файл."""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: dict) -> List[Vacancy]:
        """Получение вакансий по критериям."""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удаление вакансии из файла."""
        pass


class JSONSaver(FileHandler):
    """Класс для сохранения вакансий в JSON-файл."""

    def __init__(self, filename: str = "data/vacancies.json"):
        self.__filename = filename
        os.makedirs(os.path.dirname(self.__filename), exist_ok=True)

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавление вакансии в JSON-файл."""
        vacancies = self.__load_vacancies()
        vacancy_data = {
            "name": vacancy.name,
            "url": vacancy.url,
            "salary_from": vacancy.salary_from,
            "salary_to": vacancy.salary_to,
            "description": vacancy.description
        }
        # Проверка на дубликаты
        if vacancy_data not in vacancies:
            vacancies.append(vacancy_data)
            self.__save_vacancies(vacancies)

    def get_vacancies(self, criteria: dict) -> List[Vacancy]:
        """Получение вакансий по критериям из JSON-файла."""
        vacancies_data = self.__load_vacancies()
        filtered_data = vacancies_data

        if "keyword" in criteria:
            keyword = criteria["keyword"].lower()
            filtered_data = [v for v in filtered_data if keyword in v["description"].lower()]

        if "salary_from" in criteria and "salary_to" in criteria:
            s_from = criteria["salary_from"]
            s_to = criteria["salary_to"]
            filtered_data = [
                v for v in filtered_data
                if isinstance(v.get("salary_from"), (int, float))
                and s_from <= v["salary_from"] <= s_to
            ]

        # Преобразование обратно в объекты Vacancy
        return [
            Vacancy(
                name=v["name"],
                url=v["url"],
                salary_from=v["salary_from"],
                salary_to=v["salary_to"],
                description=v["description"]
            ) for v in filtered_data
        ]

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удаление вакансии из JSON-файла."""
        vacancies = self.__load_vacancies()
        vacancy_data = {
            "name": vacancy.name,
            "url": vacancy.url,
            "salary_from": vacancy.salary_from,
            "salary_to": vacancy.salary_to,
            "description": vacancy.description
        }
        if vacancy_data in vacancies:
            vacancies.remove(vacancy_data)
            self.__save_vacancies(vacancies)

    def __load_vacancies(self) -> list:
        """Загрузка вакансий из файла."""
        if not os.path.exists(self.__filename):
            return []
        try:
            with open(self.__filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def __save_vacancies(self, vacancies: list) -> None:
        """Сохранение вакансий в файл."""
        with open(self.__filename, "w", encoding="utf-8") as f:
            json.dump(vacancies, f, ensure_ascii=False, indent=4)
