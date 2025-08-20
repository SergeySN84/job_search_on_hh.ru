import pytest
import json
from src.file_handler import JSONSaver
from src.vacancy import Vacancy


@pytest.fixture
def temp_json_file(tmp_path):
    """Фикстура для создания временного JSON-файла."""
    return tmp_path / "test_vacancies.json"


@pytest.fixture
def json_saver(temp_json_file):
    """Фикстура для создания экземпляра JSONSaver с временным файлом."""
    return JSONSaver(str(temp_json_file))


def test_add_vacancy_creates_file(json_saver, temp_json_file):
    vacancy = Vacancy("Test Dev", "http://test.com", 50000,
                      70000, "Test description")

    # Проверяем, что файл не существует
    assert not temp_json_file.exists()

    json_saver.add_vacancy(vacancy)

    # Проверяем, что файл создан и содержит данные
    assert temp_json_file.exists()
    with open(temp_json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    assert len(data) == 1
    assert data[0]['name'] == "Test Dev"


def test_add_vacancy_avoids_duplicates(json_saver, temp_json_file):
    vacancy1 = Vacancy("Test Dev", "http://test.com", 50000,
                       70000, "Test description")
    vacancy2 = Vacancy("Test Dev", "http://test.com", 50000,
                       70000, "Test description")

    json_saver.add_vacancy(vacancy1)
    json_saver.add_vacancy(vacancy2)

    with open(temp_json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    assert len(data) == 1


def test_get_vacancies_no_filter(json_saver):
    vacancy1 = Vacancy("Python Dev", "http://p.com", 100000,
                       150000, "Python experience")
    vacancy2 = Vacancy("Java Dev", "http://j.com", 90000,
                       130000, "Java experience")
    json_saver.add_vacancy(vacancy1)
    json_saver.add_vacancy(vacancy2)

    vacancies = json_saver.get_vacancies({})

    assert len(vacancies) == 2
    # Проверяем, что объекты корректно созданы
    names = [v.name for v in vacancies]
    assert "Python Dev" in names
    assert "Java Dev" in names


def test_get_vacancies_with_keyword_filter(json_saver):
    vacancy1 = Vacancy("Python Dev", "http://p.com", 100000,
                       150000, "Python experience required")
    vacancy2 = Vacancy("Java Dev", "http://j.com", 90000,
                       130000, "Java experience required")
    json_saver.add_vacancy(vacancy1)
    json_saver.add_vacancy(vacancy2)

    vacancies = json_saver.get_vacancies({"keyword": "Python"})

    assert len(vacancies) == 1
    assert vacancies[0].name == "Python Dev"


def test_get_vacancies_with_salary_filter(json_saver):
    vacancy1 = Vacancy("High Pay Dev", "http://h.com", 150000, 200000, "...")
    vacancy2 = Vacancy("Low Pay Dev", "http://l.com", 50000, 70000, "...")
    json_saver.add_vacancy(vacancy1)
    json_saver.add_vacancy(vacancy2)

    # Фильтр: зарплата от 100000 до 180000
    vacancies = json_saver.get_vacancies({
        "salary_from": 100000,
        "salary_to": 180000
    })

    assert len(vacancies) == 1
    assert vacancies[0].name == "High Pay Dev"


def test_delete_vacancy(json_saver, temp_json_file):
    vacancy1 = Vacancy("To Delete", "http://del.com", 50000, 70000, "...")
    vacancy2 = Vacancy("To Keep", "http://keep.com", 60000, 80000, "...")
    json_saver.add_vacancy(vacancy1)
    json_saver.add_vacancy(vacancy2)

    json_saver.delete_vacancy(vacancy1)

    with open(temp_json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    assert len(data) == 1
    assert data[0]['name'] == "To Keep"


def test_delete_vacancy_not_found(json_saver, temp_json_file):
    vacancy1 = Vacancy("Exists", "http://ex.com", 50000, 70000, "...")
    vacancy2 = Vacancy("Not Added", "http://na.com", 60000, 80000, "...")
    json_saver.add_vacancy(vacancy1)

    # Пытаемся удалить вакансию, которой нет в файле
    json_saver.delete_vacancy(vacancy2)

    with open(temp_json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    assert len(data) == 1
    assert data[0]['name'] == "Exists"
