# Пилотный проект, API-тесты python
## Данный проект выполнен на платформе яндекс практикума
## 📚 Оглавление
- [Предварительные требования](#-предварительные-требования)
- [Установка и настройка](#-установка-и-настройка)
- [Запуск тестов](#-запуск-тестов)
- [Структура проекта](#-структура-проекта)
- [Генерация отчетов](#-генерация-отчетов)
- [Контакты](#-контакты)

## 🛠 Предварительные требования
Перед началом работы убедитесь, что у вас установлено:
- Python 3.8+
- pip (менеджер пакетов Python)

## ⚙️ Установка и настройка
1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/Pavel-Petrovich/Pilot_project_API_test_python.git
   cd Pilot_project_API_test_python
   
2. Создайте и активируйте виртуальное окружение (рекомендуется):
- python -m venv venv
- source venv/bin/activate  # Linux/MacOS
- venv\Scripts\activate     # Windows

3. Установите зависимости:
- pip install -r requirements.txt 

или
- pip3 install -r requirements.txt

## 🚀 Запуск тестов
### Запуск всех тестов:
- pytest tests/ -v

## 📂 Структура проекта
| Директория/Файл                | Описание                      |
|--------------------------------|-------------------------------|
| `allure_results/...`           | Allure отчёты                 |
| `tests/test_create_courier.py` | Тесты/Регистрация             |
| `tests/test_get_order_list.py` | Тесты/Получение списка        |
| `tests/test_login_courier.py`  | Тесты/Авторизация             |
| `tests/test_make_order.py`     | Тесты/Создание заказа         |
| `.gitignore`                   | Игнорируемые файлы            |
| `conftest.py`                  | Фикстуры                      |
| `data.py`                      | Файл с постоянными значениями |
| `generators.py`                | Генерация рандомных значений  |
| `README.md`                    | Этот файл                     |
| `requirements.txt`             | Список зависимостей           |

## 📈 Генерация отчетов
### Allure Report:
- pytest tests --alluredir=allure_results
- allure serve allure_results

## 📧 Контакты
### Если у вас есть вопросы или предложения по проекту, свяжитесь с автором:

Имя: [Павел]

Email: [rushennessy@gmail.com]

Telegram: [@Prohorov_Pavel]

[Вверх](#-оглавление)
