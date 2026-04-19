import pytest
import requests
import allure
from data import ResponseBody, DataForRegistration, Url


# Тесты для проверки создания нового курьера через API
class TestCreateNewCourier:

    @allure.title('Проверка успешного создания нового курьера. Handle:/api/v1/courier')
    def test_creation_courier_success(self, generate_courier_data):
        with allure.step("Подготовить данные для регистрации нового курьера"):
            test_data = generate_courier_data[0]

        with allure.step("Отправить POST-запрос для создания курьера"):
            response = requests.post(url=f'{Url.MAIN_URL}{Url.CREATE_COURIER}', json=generate_courier_data[0])

        with allure.step("Проверить код ответа и тело ответа"):
            assert response.status_code == 201
            assert response.json() == ResponseBody.COURIER_CREATION_SUCCESS

    @allure.title('Проверка ошибки при создании дубликата курьера. Handle:/api/v1/courier')
    def test_creation_courier_clone_error(self, create_courier):
        with allure.step("Подготовить данные уже существующего курьера"):
            existing_courier_data = create_courier[0]

        with allure.step("Попытаться создать дубликат курьера"):
            response = requests.post(url=f'{Url.MAIN_URL}{Url.CREATE_COURIER}', json=create_courier[0])

        with allure.step("Проверить ошибку конфликта"):
            assert response.status_code == 409
            assert response.json() == ResponseBody.COURIER_NAME_ALREADY_EXIST

    @allure.title('Проверка ошибки при неполных данных регистрации. Handle:/api/v1/courier')
    @pytest.mark.parametrize('data_setup', DataForRegistration.reg_data)
    def test_creation_courier_deficit_data_error(self, data_setup):
        with allure.step("Подготовить тестовые данные с неполными параметрами"):
            incomplete_data = data_setup

        with allure.step("Отправить запрос с неполными данными"):
            response = requests.post(url=f'{Url.MAIN_URL}{Url.CREATE_COURIER}', json=data_setup)

        with allure.step("Проверить ошибку валидации"):
            assert response.status_code == 400
            assert response.json() == ResponseBody.COURIER_REGISTRATION_NOT_ENOUGH_DATA
