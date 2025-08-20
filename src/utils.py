from typing import List
from src.vacancy import Vacancy


def sort_vacancies(vacancies: List[Vacancy]) -> List[Vacancy]:
    """Сортировка вакансий по зарплате (по убыванию)."""
    return sorted(vacancies, reverse=True)


def get_top_vacancies(vacancies: List[Vacancy], top_n: int) -> List[Vacancy]:
    """Получение топ N вакансий по зарплате."""
    sorted_vacancies = sorted(vacancies, reverse=True)
    return sorted_vacancies[:top_n]


def filter_vacancies(vacancies: List[Vacancy], filter_words: List[str]) -> List[Vacancy]:
    """Фильтрация вакансий по ключевым словам."""
    if not filter_words:
        return vacancies
    return [
        v for v in vacancies
        if any(word.lower() in v.description.lower() for word in filter_words)
    ]


def print_vacancies(vacancies: List[Vacancy]) -> None:
    """Вывод вакансий в читаемом виде."""
    if not vacancies:
        print("Вакансии не найдены.")
        return
    for i, vacancy in enumerate(vacancies, 1):
        print(f"{i}. {vacancy.name}")
        print(f"   Ссылка: {vacancy.url}")
        print(f"   Зарплата: от {vacancy.salary_from} до {vacancy.salary_to}")
        print(f"   Описание: {vacancy.description}\n")
