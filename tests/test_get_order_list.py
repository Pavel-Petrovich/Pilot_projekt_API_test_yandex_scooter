import requests
import allure
from data import Flags, Url



# Тесты для проверки получения списка заказов через API
class TestOrdersList:

    @allure.title('Проверка успешного получения списка заказов. Handle:/api/v1/orders')
    def test_successful_get_order_list(self):

        with allure.step("Отправка GET-запроса для получения списка заказов"):
            response = requests.get(f"{Url.MAIN_URL}{Url.GET_ORDER_LIST}")

        with allure.step("Проверка статус-кода ответа"):
            assert response.status_code == 200, (f"Ожидался статус-код 200, получен {response.status_code}")

        with allure.step("Проверка наличия флага успешного выполнения в ответе"):
            assert Flags.SUCCESSFUL_GET_ORDER_LIST in response.json(), (f"Флаг {Flags.SUCCESSFUL_GET_ORDER_LIST} отсутствует в ответе")
