import requests
from abc import ABC, abstractmethod


class API(ABC):
    """Абстрактный класс для работы с API."""

    @abstractmethod
    def _connect(self, url: str) -> dict:
        """Подключение к API и получение данных."""
        pass

    @abstractmethod
    def get_vacancies(self, search_query: str) -> list:
        """Получение вакансий по поисковому запросу."""
        pass


class HeadHunterAPI(API):
    """Класс для работы с API HeadHunter."""

    def __init__(self):
        self.__base_url = "https://api.hh.ru/vacancies"

    def _connect(self, url: str, params: dict) -> dict:
        """Приватный метод для подключения к API."""
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()  # Проверка статус-кода
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка подключения к API: {e}")
            return {}

    def get_vacancies(self, search_query: str, per_page: int = 20) -> list:
        """Получение вакансий с hh.ru."""
        params = {
            "text": search_query,
            "per_page": per_page,
            "area": 113  # Россия
        }
        data = self._connect(self.__base_url, params)
        return data.get("items", [])
