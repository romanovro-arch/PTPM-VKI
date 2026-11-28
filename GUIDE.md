# 🛡️ Руководство к защите лабораторной работы № 6 (финальная)

## 📌 Паспорт работы
* **Тема:** «Автоматизированное UI-тестирование веб-приложений с использованием Page Object Model»
* **Выбранный веб-стенд:** Simple Calculator (`https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/`)
* **Дисциплина:** Проектирование и тестирование программных модулей (ПТПМ)
* **Студент:** Романов Р. О.
* **Преподаватель:** Кошман В. Е.
* **Ветка Git:** `Lab6`

---

## 🚀 Команды для демонстрации преподавателю

### 1. Запуск всех 12 UI-тестов (быстрый режим, headless Chrome):
```powershell
python -m unittest discover -s tests -v
```
*(или `python -m unittest tests/test_calculator.py -v`)*

### 2. Визуальный запуск с живыми окнами Chrome (для наглядной демонстрации):
```powershell
$env:HEADLESS="0"; python -m unittest discover -s tests -v
```
*(После показа вернуть обратно, чтобы браузер не мелькал: `Remove-Item Env:HEADLESS` или `$env:HEADLESS="1"`)*

---

## 🏗️ Архитектура проекта (строго по ТЗ)

```text
PTPM-VKI/
├── .gitignore
├── README.md                  # Техническое задание ЛР № 6
├── requirements.txt           # Зависимости проекта (selenium==4.54.0)
├── GUIDE.md                   # Шпаргалка к защите
├── pages/                     # Модуль 1: Компоненты страниц (Page Objects)
│   ├── __init__.py            # Экспорт BasePage, CalculatorPage
│   ├── base_page.py           # Базовый класс с явными ожиданиями WebDriverWait
│   └── calculator_page.py     # Page Object для Simple Calculator
└── tests/                     # Модуль 2: Автотесты (без driver.find_element!)
    ├── __init__.py
    └── test_calculator.py     # 12 независимых UI-тестов (unittest.TestCase)
```

---

## 🧩 Паттерн Page Object Model (POM) и принципы ООП

### В чём суть Page Object Model?
Главная идея POM — жёстко разделить **логику тестов («ЧТО проверяем»)** и **логику работы с интерфейсом («КАК ищем элементы и кликаем»)**.
* В [`tests/test_calculator.py`](file:///d:/ShareCode/Programming/Heka%20Solo%20Working/AI/PTPM-VKI/tests/test_calculator.py) **нет ни одного `driver.find_element` или `By`** — тесты вызывают только понятные методы вроде `self.page.calculate(15, 7, "+")`.
* Если завтра на сайте поменяют вёрстку (`ng-model="a"` заменят на `id="first"`), придётся поправить **только одну строчку локатора** в `CalculatorPage`, а не переписывать все 12 тестов.

### Принципы ООП в коде:
| Принцип ООП | Где в коде | Как работает |
| :--- | :--- | :--- |
| **Наследование** | `class CalculatorPage(BasePage)` | Наследует от [`BasePage`](file:///d:/ShareCode/Programming/Heka%20Solo%20Working/AI/PTPM-VKI/pages/base_page.py) переиспользуемые обёртки с `WebDriverWait` (`_open`, `_find`, `_click`, `_type`, `_select_by_value`, `_get_text`). |
| **Инкапсуляция** | `_FIRST_NUMBER_INPUT`, `_OPERATION_SELECT`, `_driver`, `_wait` | Локаторы `By` (кортежи) и объект драйвера скрыты как защищённые поля с `_`. Снаружи доступны только бизнес-методы страницы. |
| **Абстракция** | Методы `enter_first_number`, `select_operation`, `calculate`, `get_result_text` | Тест работает на языке предметной области («ввести число», «выбрать операцию»), не зная про Selenium `Select` и CSS-селекторы. |
| **Полиморфизм** | Расширение `BasePage` конкретными страницами | Единый базовый интерфейс работы со страницами и единый механизм ожиданий переиспользуется любой дочерней страницей. |

---

## 🧪 Что проверяют тесты (`tests/test_calculator.py` — 12 тестов)

1. `test_initial_state_and_operations` — стартовое состояние `0 + 0 = 0` и список доступных операций `['+', '-', '*', '/']`.
2. `test_addition` — сложение (`15 + 7 = 22`) и чтение чистого результата.
3. `test_subtraction_positive_and_negative_result` — вычитание с положительным и отрицательным результатом (`20 - 8 = 12`, `3 - 10 = -7`).
4. `test_multiplication` — умножение обычное, на ноль и на отрицательное число.
5. `test_division_integer_and_float` — целочисленное и дробное деление (`20 / 4 = 5`, `5.5 / 2 = 2.75`).
6. `test_exponentiation_not_supported_in_ui` — проверка требования `**` из ТЗ: на живом стенде в `<select>` есть только 4 операции, при передаче `**` `select_operation` предсказуемо выбрасывает `ValueError`.
7. `test_division_by_zero_returns_null` — деление на ноль (`10 / 0`, `0 / 0`, `-10 / 0` → отображает `null`).
8. `test_increment_and_decrement_buttons` — нажатие кнопок `+1` / `-1` у обоих операндов (`inca`, `deca`, `incb`, `decb`).
9. `test_boundary_zeros_and_negative_operands` — граничные нули (`0 - 0 = 0`) и отрицательные операнды.
10. `test_boundary_floats_and_large_numbers` — вещественные числа (`0.1 + 0.2`, учитывается особенность IEEE 754 через `assertAlmostEqual`) и большие числа (`1000000 * 1000000`).
11. `test_clear_inputs_resets_result` — очистка полей сбрасывает расчёт к `0 + 0 = 0`.
12. `test_invalid_non_numeric_input` — нечисловой ввод (`"abc" + 5` → `null + 5 = null`).

---

## 🎯 Шпаргалка для защиты (ответы на вопросы Кошмана В. Е.)

* **«Почему в `tests/` запрещено писать `driver.find_element`?»**
  * «Это нарушает паттерн Page Object Model: тесты смешиваются с деталями HTML-вёрстки, и при любом изменении селектора на сайте ломается весь набор тестов вместо одного файла страницы в `pages/`».
* **«Зачем `WebDriverWait` вместо `time.sleep()` и `implicitly_wait`?»**
  * «`time.sleep()` тормозит тесты лишним ожиданием или падает, если страница грузится чуть дольше. Неявное ожидание (`implicitly_wait`) только ждёт появления элемента в DOM, но не проверяет видимость или кликабельность и плохо комбинируется с явными. `WebDriverWait` с `expected_conditions` опрашивает DOM каждые 0.5 секунды и двигается дальше сразу, как только элемент стал видимым или кликабельным».
* **«Чем отличается `driver.close()` от `driver.quit()` в `tearDown()`?»**
  * «`driver.close()` закрывает только текущую вкладку, оставляя фоновый процесс `chromedriver` висеть в памяти. `driver.quit()` закрывает все окна браузера и полностью завершает сессию драйвера, поэтому в `tearDown()` обязательно используем именно `quit()`».
* **«Откуда взялся `chromedriver`, если мы его отдельно не скачивали?»**
  * «Начиная с Selenium 4.6, в библиотеку встроен **Selenium Manager** — при вызове `webdriver.Chrome()` он сам определяет версию браузера Chrome и автоматически скачивает нужный драйвер».
* **«Зачем в `setUp()` оборачивать `self.page.open()` в `try / except`?»**
  * «В `unittest` при падении внутри `setUp()` метод `tearDown()` автоматически не вызывается. Если сайт не откроется по таймауту, `try / except` гарантирует вызов `self.driver.quit()`, чтобы окно Chrome не осталось висеть в памяти».
* **«Почему операция `**` в тесте проверяется через `assertRaises(ValueError)`?»**
  * «В ТЗ указаны `+`, `-`, `*`, `/`, `**`, но на реальной демо-странице GlobalSQA в выпадающем списке `<select ng-model="operation">` физически есть только `+`, `-`, `*`, `/`. Вместо того чтобы пропускать `**` молча, тест проверяет её отсутствие в списке опций и выброс `ValueError` при попытке выбрать неподдерживаемую операцию».
* **«Почему в [`BasePage._clear`](file:///d:/ShareCode/Programming/Heka%20Solo%20Working/AI/PTPM-VKI/pages/base_page.py#L29-L33) используется `Ctrl+A` и `Backspace`, а не стандартный `.clear()`?»**
  * «На AngularJS-полях стандартный Selenium `.clear()` очищает текст визуально в DOM, но без реального нажатия клавиш не срабатывает событие обновления модели (`ng-model`), и старый результат остаётся на экране. Комбинация `Ctrl+A` + `Backspace` имитирует живого пользователя и корректно сбрасывает расчёт».
