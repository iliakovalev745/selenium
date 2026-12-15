# Selenium-тесты калькулятора процентов — вариант 1

Проект проверяет страницу Percentage Calculator сайта calculator.net с использованием Selenium 4 и pytest.

## Что проверяется

- Режим «What is X% of Y».
- Режим «X is what % of Y».
- Режим «X is Y% of what».
- Пять параметризованных наборов данных для основного режима.
- Дополнительные корректные расчёты в двух остальных режимах.
- Нулевые, отрицательные и дробные значения.
- Пустой ввод, буквенный ввод и очень длинное число.
- Читаемость и числовой формат результата.
- Очистка полей через Clear/Reset.
- Сохранение скриншотов при падении теста.

Все ожидания Selenium выполняются через WebDriverWait. `time.sleep()` не используется. Локаторы и ожидания находятся в Page Object, проверки — в тестах.

## Требования

- Python 3.10 или новее.
- Google Chrome или Mozilla Firefox.
- Интернет для открытия calculator.net.
- Для Chrome Selenium Manager автоматически подбирает драйвер при наличии доступа к интернету.

## Установка в PyCharm

1. Распаковать архив.
2. Открыть папку `selenium_percent_variant1` через **File → Open**.
3. Открыть терминал PyCharm.
4. Создать виртуальное окружение:

```bash
python -m venv .venv
```

5. Активировать его.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

Linux/macOS:

```bash
source .venv/bin/activate
```

6. Установить зависимости:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Какой файл запускать

Основной запуск выполняется из корня проекта командой:

```bash
pytest
```

В PyCharm можно открыть `tests/test_percent_calculator.py` и нажать зелёный треугольник рядом с тестом или запустить весь файл.

Запустить только тесты трёх режимов:

```bash
pytest tests/test_percent_calculator.py
```

## Режим браузера

По умолчанию Chrome запускается в headless-режиме без видимого окна.

Windows PowerShell:

```powershell
$env:HEADLESS="false"
pytest
```

Windows CMD:

```cmd
set HEADLESS=false
pytest
```

Linux/macOS:

```bash
HEADLESS=false pytest
```

Для Firefox:

Windows PowerShell:

```powershell
$env:BROWSER="firefox"
pytest
```

Linux/macOS:

```bash
BROWSER=firefox pytest
```

## Результаты

Pytest выводит список проверок и итоговое количество passed/failed. Если тест падает, скриншот сохраняется в `screenshots/`.

## Структура

```text
selenium_percent_variant1/
├── pages/
│   ├── __init__.py
│   └── percent_calculator_page.py
├── tests/
│   ├── __init__.py
│   └── test_percent_calculator.py
├── data/
│   └── percent_cases.json
├── utils/
│   ├── __init__.py
│   └── driver_factory.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Загрузка на GitHub

1. Создать новый репозиторий на https://github.com/new.
2. Назвать его, например, `selenium-percent-calculator`.
3. Не добавлять автоматически README, `.gitignore` или лицензию, поскольку они уже есть в проекте.
4. Открыть терминал PyCharm в корневой папке проекта.
5. Выполнить команды, заменив адрес на URL своего репозитория:

```bash
git init
git add .
git commit -m "Add Selenium percentage calculator tests"
git branch -M main
git remote add origin https://github.com/ВАШ_ЛОГИН/selenium-percent-calculator.git
git push -u origin main
```

Если Git попросит авторизацию, войти через браузер или использовать Personal Access Token. Пароль от аккаунта GitHub в терминал вводить не нужно.

При следующих изменениях:

```bash
git add .
git commit -m "Update Selenium tests"
git push
```
