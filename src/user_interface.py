from src.api import HeadHunterAPI
from src.vacancy import Vacancy
from src.file_handler import JSONSaver
from src.utils import sort_vacancies, get_top_vacancies, filter_vacancies, print_vacancies


def user_interaction() -> None:
    """Функция для взаимодействия с пользователем."""
    print("Добро пожаловать в поиск вакансий с hh.ru!")

    # Получение данных от пользователя
    search_query = input("Введите поисковый запрос (Например, 'Python'): ")
    try:
        top_n = int(input("Введите количество вакансий для вывода в топ N: "))
    except ValueError:
        print("Некорректное значение для N. Установлено значение по умолчанию: 5.")
        top_n = 5

    filter_words_input = input("Введите ключевые слова для фильтрации (через пробел): ")
    filter_words = filter_words_input.split() if filter_words_input else []

    salary_input = input("Введите диапазон зарплат (например, 100000-150000): ")
    salary_from, salary_to = 0, float('inf')
    if salary_input:
        try:
            salary_parts = salary_input.split('-')
            salary_from = int(salary_parts[0].strip())
            salary_to = int(salary_parts[1].strip()) if len(salary_parts) > 1 else float('inf')
        except (ValueError, IndexError):
            print("Некорректный формат зарплаты. Фильтрация по зарплате будет пропущена.")

    # Получение вакансий с API
    api = HeadHunterAPI()
    raw_vacancies = api.get_vacancies(search_query)
    vacancies = Vacancy.cast_to_object_list(raw_vacancies)

    # Сохранение в файл
    saver = JSONSaver()
    for vacancy in vacancies:
        saver.add_vacancy(vacancy)

    # Фильтрация и сортировка
    filtered_vacancies = filter_vacancies(vacancies, filter_words)
    if salary_input:
        filtered_vacancies = [
            v for v in filtered_vacancies
            if v.salary_from >= salary_from and v.salary_to <= salary_to
        ]
    sorted_vacancies = sort_vacancies(filtered_vacancies)
    top_vacancies = get_top_vacancies(sorted_vacancies, top_n)

    # Вывод результата
    print("\n--- Результаты поиска ---")
    print_vacancies(top_vacancies)
