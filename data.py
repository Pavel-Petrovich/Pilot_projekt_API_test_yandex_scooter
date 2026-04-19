import generators


# Класс для хранения URL-адресов API Яндекс Самоката
class Url:
    MAIN_URL = 'http://qa-scooter.praktikum-services.ru/' # Основной URL сервиса
    CREATE_COURIER = 'api/v1/courier' # Создание аккаунта курьера
    COURIER_LOGIN = 'api/v1/courier/login'  # Авторизация курьера
    COURIER_DELETE = 'api/v1/courier/'  # Удаление курьера (требуется ID)
    CREATE_ORDER = 'api/v1/orders'  # Создание заказа
    GET_ORDER_LIST = 'api/v1/orders'  # Получение списка заказов
    ORDER_CANCEL = 'api/v1/orders/cancel?track='  # Отмена заказа
    TRACK_ORDER = '/api/v1/orders/track?t='  # Отслеживание заказа


# Тестовые данные для создания заказа
class DataForOrder:
    order_data = {
        "firstName": "Виктор",
        "lastName": "Палыч",
        "address": "Ленина 17",
        "metroStation": 3,
        "phone": "+79998887766",
        "rentTime": 3,
        "deliveryDate": "2025-06-30",
        "comment": "Тише едешь, дальше будешь"
    }
    # Варианты цветов для самоката
    scooter_color = [['BLACK'], ['GREY'], (['BLACK', 'GREY']), ['']]


# Тестовые данные для регистрации курьера
class DataForRegistration:
    reg_data = [{'password': generators.password_generator(), 'firstName': generators.name_generator()},
                {'login': generators.login_generator(), 'firstName': generators.name_generator()}]


# Ожидаемые тела ответов API
class ResponseBody:
    COURIER_CREATION_SUCCESS = {'ok': True}
    COURIER_NAME_ALREADY_EXIST = {'code': 409,'message': 'Этот логин уже используется. Попробуйте другой.'}
    COURIER_REGISTRATION_NOT_ENOUGH_DATA = {'code': 400, 'message': 'Недостаточно данных для создания учетной записи'}
    COURIER_ACCOUNT_NOT_FOUND = {'code': 404, 'message': 'Учетная запись не найдена'}
    COURIER_LOGIN_NOT_ENOUGH_DATA = {'code': 400, 'message': 'Недостаточно данных для входа'}


# Флаги для проверки успешности операций
class Flags:
    SUCCESSFUL_ORDER_CREATION = 'track'  # Флаг успешного создания заказа
    SUCCESSFUL_GET_ORDER_LIST = 'orders'  # Флаг успешного получения списка заказов
