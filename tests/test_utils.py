import pytest
from src.vacancy import Vacancy
from src.utils import sort_vacancies, get_top_vacancies, filter_vacancies, print_vacancies


@pytest.fixture
def sample_vacancies():
    return [
        Vacancy("Lowest", "http://1", 50000, 70000, "desc1"),
        Vacancy("Highest", "http://2", 150000, 200000, "desc2"),
        Vacancy("Middle", "http://3", 100000, 150000, "desc3"),
    ]


def test_sort_vacancies(sample_vacancies):
    sorted_vacancies = sort_vacancies(sample_vacancies)
    assert sorted_vacancies[0].name == "Highest"
    assert sorted_vacancies[1].name == "Middle"
    assert sorted_vacancies[2].name == "Lowest"


def test_get_top_vacancies(sample_vacancies):
    top_2 = get_top_vacancies(sample_vacancies, 2)
    assert len(top_2) == 2
    assert top_2[0].name == "Highest"

    # Тест с N больше, чем количество вакансий
    top_10 = get_top_vacancies(sample_vacancies, 10)
    assert len(top_10) == 3


def test_filter_vacancies_with_keywords(sample_vacancies):
    filtered = filter_vacancies(sample_vacancies, ["Python", "experience"])
    # Предполагаем, что ни одна вакансия не содержит этих слов
    assert len(filtered) == 0

    # Добавим вакансию с ключевым словом
    sample_vacancies.append(Vacancy("Python Guru", "http://4", 200000,
                                    300000, "Must have Python experience"))
    filtered_with_python = filter_vacancies(sample_vacancies, ["Python"])
    assert len(filtered_with_python) == 1
    assert filtered_with_python[0].name == "Python Guru"


def test_filter_vacancies_without_keywords(sample_vacancies):
    filtered = filter_vacancies(sample_vacancies, [])
    assert len(filtered) == len(sample_vacancies)

    # Тест с None
    filtered_none = filter_vacancies(sample_vacancies, None)
    assert len(filtered_none) == len(sample_vacancies)


def test_print_vacancies(capsys, sample_vacancies):
    # Печатаем одну вакансию
    print_vacancies([sample_vacancies[1]])

    # Получаем захваченный вывод
    captured = capsys.readouterr()
    output = captured.out

    assert "Highest" in output
    assert "http://2" in output
    assert "от 150000 до 200000" in output


def test_print_vacancies_empty_list(capsys):
    # Печатаем пустой список
    print_vacancies([])

    # Получаем захваченный вывод
    captured = capsys.readouterr()
    output = captured.out

    assert "Вакансии не найдены." in output
