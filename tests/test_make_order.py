import allure
import pytest
import requests
from data import DataForOrder, Flags


# Тесты для проверки создания заказа с различными вариантами цветов самоката
class TestCreationOrder:

    @allure.title('Проверка создания заказа с различными комбинациями цветов самоката (Один цвет; Два цвета; Без указания цвета). Handle:/api/v1/orders')
    @pytest.mark.parametrize('scooter_color', DataForOrder.scooter_color)
    def test_create_order_with_diff_colors(self, scooter_color, create_and_cancel_order):
        with allure.step("Подготовить тестовые данные с цветом"):
            order_data = DataForOrder.order_data.copy()  # Создаем копию, чтобы не модифицировать оригинал
            order_data['color'] = scooter_color

        with allure.step("Создать новый заказ через API"):
            response = create_and_cancel_order(order_data)

        with allure.step("Проверить успешное создание заказа"):
            assert response.status_code == 201, (f"Ожидался статус-код 201, получен {response.status_code}")
            assert Flags.SUCCESSFUL_ORDER_CREATION in response.json(), (f"Флаг {Flags.SUCCESSFUL_ORDER_CREATION} отсутствует в ответе")
