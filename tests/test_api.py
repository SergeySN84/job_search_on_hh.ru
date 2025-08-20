import requests
from src.api import HeadHunterAPI


def test_get_vacancies_success(mocker):
    # Настройка мока
    mock_response = mocker.Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "items": [
            {"id": "1", "name": "Test Vacancy 1"},
            {"id": "2", "name": "Test Vacancy 2"}
        ]
    }
    mocker.patch('src.api.requests.get', return_value=mock_response)

    # Вызов тестируемого метода
    api = HeadHunterAPI()
    vacancies = api.get_vacancies("Python", per_page=2)

    # Проверки
    assert len(vacancies) == 2
    assert vacancies[0]['name'] == "Test Vacancy 1"
    # Проверка вызова requests.get с правильными параметрами
    requests.get.assert_called_once()
    args, kwargs = requests.get.call_args
    assert kwargs['params']['text'] == "Python"
    assert kwargs['params']['per_page'] == 2
    assert kwargs['params']['area'] == 113  # Россия


def test_get_vacancies_http_error(mocker, capsys):
    # Настройка мока для ошибки
    mocker.patch('src.api.requests.get',
                 side_effect=requests.exceptions.HTTPError("404 Not Found"))

    # Вызов тестируемого метода
    api = HeadHunterAPI()
    vacancies = api.get_vacancies("InvalidQuery")

    # Проверки
    assert vacancies == []  # Должен вернуть пустой список

    # Проверка вывода в консоль
    captured = capsys.readouterr()
    assert "Ошибка подключения к API: 404 Not Found" in captured.out
