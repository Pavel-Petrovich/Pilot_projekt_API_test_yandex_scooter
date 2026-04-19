import generators
import requests
import pytest
from data import Url, Flags


@pytest.fixture
def create_courier():
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.name_generator()
    create_courier_body = {'login': login, 'password': password, 'first_name': name}
    login_courier_body = {'login': login, 'password': password}
    requests.post(f'{Url.MAIN_URL}{Url.CREATE_COURIER}', json=create_courier_body)
    login_courier = requests.post(f'{Url.MAIN_URL}{Url.COURIER_LOGIN}', json=login_courier_body)
    yield [create_courier_body, login_courier_body, login, password]
    requests.delete(f'{Url.MAIN_URL}{Url.COURIER_DELETE}{login_courier.json()["id"]}')


@pytest.fixture
def generate_courier_data():
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.name_generator()
    create_courier_body = {'login': login, 'password': password, 'first_name': name}
    login_courier_body = {'login': login, 'password': password}
    yield [create_courier_body, login_courier_body]
    login_courier = requests.post(f'{Url.MAIN_URL}{Url.COURIER_LOGIN}', json=login_courier_body)
    requests.delete(f'{Url.MAIN_URL}{Url.COURIER_DELETE}{login_courier.json()["id"]}')


@pytest.fixture
def create_and_cancel_order():
    orders_to_cancel = []

    def create_order(order_data):
        # Создание заказа
        response = requests.post(
            f'{Url.MAIN_URL}{Url.CREATE_ORDER}', json=order_data)
        if response.status_code == 201:
            track = response.json().get(Flags.SUCCESSFUL_ORDER_CREATION)
            if track:
                orders_to_cancel.append(track)
        return response

    yield create_order

    # Отмена всех созданных заказов после теста
    for track in orders_to_cancel:
        requests.put(f'{Url.MAIN_URL}{Url.ORDER_CANCEL}{track}')
