from typing import Optional, Any


class Vacancy:
    """Класс для работы с вакансиями"""
    __slots__ = ('__name', '__url', '__salary_from', '__salary_to', '__description')

    def __init__(self, name: str, url: str, salary_from: Optional[int], salary_to: Optional[int], description: str):
        self.__name = self.__validate_name(name)
        self.__url = self.__validate_url(url)
        self.__salary_from = self.__validate_salary(salary_from)
        self.__salary_to = self.__validate_salary(salary_to)
        self.__description = self.__validate_description(description)

    @staticmethod
    def __validate_name(name: str) -> str:
        return name if name else "Название не указано"

    @staticmethod
    def __validate_url(url: str) -> str:
        return url if url.startswith("http") else "Ссылка недействительна"

    @staticmethod
    def __validate_salary(salary: Any) -> int:
        return salary if isinstance(salary, int) and salary >= 0 else 0

    @staticmethod
    def __validate_description(description: str) -> str:
        return description if description else "Описание отсутствует"

    @property
    def name(self) -> str:
        return self.__name

    @property
    def url(self) -> str:
        return self.__url

    @property
    def salary_from(self) -> int:
        return self.__salary_from

    @property
    def salary_to(self) -> int:
        return self.__salary_to

    @property
    def description(self) -> str:
        return self.__description

    def __lt__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary_from < other.salary_from

    def __le__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary_from <= other.salary_from

    def __gt__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary_from > other.salary_from

    def __ge__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary_from >= other.salary_from

    def __eq__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary_from == other.salary_from

    def __ne__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.salary_from != other.salary_from

    def __repr__(self) -> str:
        return (f"Vacancy(name'{self.__name}', url='{self.__url}',"
                f"salary_from={self.__salary_from}, salary_to={self.__salary_to},"
                f"description'{self.__description[:50]}...')")

    @classmethod
    def cast_to_object_list(cls, vacancies_list) -> list:
        """Преобразование списка словарей в список объектов Vacancy."""
        vacancies = []
        for item in vacancies_list:
            name = item.get("name", "")
            url = item.get("alternate_url", "")
            salary = item.get("salary")
            salary_from = salary.get("from") if salary else 0
            salary_to = salary.get("to") if salary else 0
            description = item.get("snippet", {}).get("requirement", "")
            vacancies.append(cls(name, url, salary_from, salary_to, description))
        return vacancies
