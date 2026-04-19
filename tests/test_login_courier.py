import allure
import requests
from generators import login_generator, password_generator
from data import ResponseBody, Url


# Тесты для проверки авторизации курьера в системе
class TestLoginCourier:

    @allure.title('Проверка успешной авторизации с корректными данными. Handle:/api/v1/courier/login')
    def test_successful_courier_login(self, create_courier):
        with allure.step("Подготовить данные существующего курьера"):
            login_data = create_courier[1]

        with allure.step("Отправить запрос на авторизацию"):
            response = requests.post(url=f"{Url.MAIN_URL}{Url.COURIER_LOGIN}", json=create_courier[1])

        with allure.step("Проверить успешную авторизацию"):
            courier_id = response.json()
            assert response.status_code == 200, "Ожидался статус-код 200"
            assert courier_id != '', "ID курьера не должен быть пустым"

    @allure.title('Проверка авторизации с несуществующими учетными данными. Handle:/api/v1/courier/login')
    def test_unregistered_courier_login(self):
        with allure.step("Сгенерировать случайные учетные данные"):
            login_data = {'login': login_generator(), 'password': password_generator()}

        with allure.step("Отправить запрос с несуществующими данными"):
            response = requests.post(url=f"{Url.MAIN_URL}{Url.COURIER_LOGIN}", json=login_data)

        with allure.step("Проверить ошибку 'Учетная запись не найдена'"):
            assert response.status_code == 404, "Ожидался статус-код 404"
            assert response.json() == ResponseBody.COURIER_ACCOUNT_NOT_FOUND

    @allure.title('Проверка ошибки при авторизации с пустым паролем. Handle:/api/v1/courier/login')
    def test_courier_login_empty_password_error(self, create_courier):
        with allure.step("Подготовить данные с пустым паролем"):
            test_data = {'login': create_courier[2],'password': ''}

        with allure.step("Отправить запрос с неполными данными"):
            response = requests.post(url=f"{Url.MAIN_URL}{Url.COURIER_LOGIN}", json=test_data)

        with allure.step("Проверить ошибку 'Недостаточно данных для входа'"):
            assert response.status_code == 400, "Ожидался статус-код 400"
            assert response.json() == ResponseBody.COURIER_LOGIN_NOT_ENOUGH_DATA

    @allure.title('Проверка ошибки при авторизации с пустым логином. Handle:/api/v1/courier/login')
    def test_courier_login_empty_login_error(self, create_courier):
        with allure.step("Подготовить данные с пустым логином"):
            test_data = {'login': '', 'password': create_courier[3]}

        with allure.step("Отправить запрос с неполными данными"):
            response = requests.post(url=f"{Url.MAIN_URL}{Url.COURIER_LOGIN}", json=test_data)

        with allure.step("Проверить ошибку 'Недостаточно данных для входа'"):
            assert response.status_code == 400, "Ожидался статус-код 400"
            assert response.json() == ResponseBody.COURIER_LOGIN_NOT_ENOUGH_DATA
