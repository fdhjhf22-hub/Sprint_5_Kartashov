# Проект автотестов для Stellar Burgers (Firefox)

## Описание
UI-тесты для сайта Stellar Burgers. Проверяются: регистрация, вход, личный кабинет, конструктор, выход.

## Технологии
- Python 3.9+
- Selenium WebDriver
- pytest
- Firefox + geckodriver (автоматически через webdriver-manager)

## Запуск
1. Установить зависимости: `pip install selenium pytest webdriver-manager`
2. Запустить тесты: `pytest -v tests/`