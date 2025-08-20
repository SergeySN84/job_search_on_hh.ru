from src.vacancy import Vacancy


def test_vacancy_initialization_valid_data():
    v = Vacancy(
        name="Python Developer",
        url="https://hh.ru/vacancy/123456",
        salary_from=100000,
        salary_to=150000,
        description="Опыт работы с Python 3+"
    )
    assert v.name == "Python Developer"
    assert v.url == "https://hh.ru/vacancy/123456"
    assert v.salary_from == 100000
    assert v.salary_to == 150000
    assert v.description == "Опыт работы с Python 3+"


def test_vacancy_initialization_invalid_name():
    v = Vacancy(
        name="",
        url="https://hh.ru/vacancy/123456",
        salary_from=100000,
        salary_to=150000,
        description="Описание"
    )
    assert v.name == "Название не указано"


def test_vacancy_initialization_invalid_url():
    v = Vacancy(
        name="Dev",
        url="not_a_url",
        salary_from=100000,
        salary_to=150000,
        description="Описание"
    )
    assert v.url == "Ссылка недействительна"


def test_vacancy_initialization_invalid_salary():
    v = Vacancy(
        name="Dev",
        url="https://hh.ru/vacancy/123456",
        salary_from="not_a_number",
        salary_to=-50000,
        description="Описание"
    )
    assert v.salary_from == 0
    assert v.salary_to == 0


def test_vacancy_initialization_invalid_description():
    v = Vacancy(
        name="Dev",
        url="https://hh.ru/vacancy/123456",
        salary_from=100000,
        salary_to=150000,
        description=""
    )
    assert v.description == "Описание отсутствует"


def test_vacancy_comparison():
    v1 = Vacancy("Dev1", "http://1", 100000, 150000, "...")
    v2 = Vacancy("Dev2", "http://2", 120000, 170000, "...")
    v3 = Vacancy("Dev3", "http://3", 100000, 150000, "...")

    assert v1 < v2
    assert v2 > v1
    assert not (v1 > v2)
    assert v1 <= v2
    assert v1 >= v3
    assert v1 == v3
    assert v1 != v2


def test_cast_to_object_list():
    # Тестовые данные, имитирующие ответ API
    raw_data = [
        {
            "name": "Python Developer",
            "alternate_url": "https://hh.ru/vacancy/100",
            "salary": {"from": 100000, "to": 150000},
            "snippet": {"requirement": "Опыт работы с Python 3+"}
        },
        {
            "name": "Java Developer",
            "alternate_url": "https://hh.ru/vacancy/200",
            "salary": None,
            "snippet": {"requirement": "Опыт работы с Java"}
        }
    ]

    vacancies = Vacancy.cast_to_object_list(raw_data)

    assert len(vacancies) == 2
    assert isinstance(vacancies[0], Vacancy)
    assert vacancies[0].name == "Python Developer"
    assert vacancies[0].salary_from == 100000
    assert vacancies[1].salary_from == 0
    assert vacancies[1].description == "Опыт работы с Java"
