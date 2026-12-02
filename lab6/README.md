# Задача 8: Калькулятор индекса массы тела (ИМТ) с категориями

**Студент:** Григоренко Д. В.
**Вариант:** 8
**Лабораторная работа №6:** CI/CD Pipeline (Python 3, pytest, pytest-cov, GitHub Actions)

## Постановка задачи (Вариант 8)

Реализовать калькулятор индекса массы тела (ИМТ) с категориями:

- `bmi(weight_kg: float, height_m: float) -> float` — расчёт ИМТ по формуле `weight / height^2`.
  При весе или росте `<= 0` функция должна выбрасывать `ValueError`.
- `bmi_category(weight_kg: float, height_m: float) -> str` — классификация ИМТ:
  - `underweight` — ИМТ < 18.5
  - `normal` — 18.5 ≤ ИМТ < 25
  - `overweight` — 25 ≤ ИМТ < 30
  - `obesity` — ИМТ ≥ 30

Требования: покрытие тестами >= 90%, автоматический запуск тестов в CI (GitHub Actions),
публикация статической страницы документации на GitHub Pages.

## Структура проекта

```
lab6/
├── main.py            # Тестируемый модуль (bmi, bmi_category)
├── test_main.py       # Юнит-тесты pytest
├── requirements.txt   # Зависимости (pytest, pytest-cov)
└── pages/
    └── index.html     # Статическая страница для GitHub Pages
.github/
└── workflows/
    └── ci.yml         # Пайплайн CI/CD
```

## Как устроен CI/CD

Пайплайн описан в `.github/workflows/ci.yml` и запускается на каждый `push`
в ветки `lab-06` и `main`, а также на `pull_request` в `main`.

Стадии пайплайна:

1. **Checkout** — `actions/checkout@v4`: клонирование репозитория в раннер.
2. **Setup Python** — `actions/setup-python@v5`: установка Python 3.11.
3. **Install dependencies** — обновление `pip` и установка зависимостей из `lab6/requirements.txt`.
4. **Run tests with coverage** — запуск `pytest lab6/test_main.py --cov=lab6.main --cov-report=term-missing`.
   Если хотя бы один тест падает, сборка завершается ошибкой и деплой не выполняется.
5. **Deploy to GitHub Pages** — `peaceiris/actions-gh-pages@v3`: публикация содержимого
   `./lab6/pages` на GitHub Pages. Стадия выполняется только при `push` в ветку `lab-06`
   (условие `if: github.ref == 'refs/heads/lab-06' && github.event_name == 'push'`).

## Как запустить тесты локально

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r lab6/requirements.txt
pytest lab6/test_main.py
```

## Как получить отчёт о покрытии

```bash
pytest lab6/test_main.py --cov=lab6.main --cov-report=term-missing
```

Для HTML-отчёта можно добавить `--cov-report=html` (артефакты складываются в `htmlcov/`,
который добавлен в `.gitignore`).

## Результат покрытия

Фактический вывод команды `pytest lab6/test_main.py --cov=lab6.main --cov-report=term-missing`:

```text
============================= test session starts =============================
platform win32 -- Python 3.14.6, pytest-9.2.0, pluggy-1.7.0
rootdir: D:\shukin\sklad
plugins: bdd-9.0.1, cov-7.1.0
collected 20 items

lab6\test_main.py ....................                                   [100%]

=============================== tests coverage ================================
_______________ coverage: platform win32, python 3.14.6-final-0 _______________

Name           Stmts   Miss  Cover   Missing
--------------------------------------------
lab6\main.py      13      0   100%
--------------------------------------------
TOTAL             13      0   100%
============================= 20 passed in 0.06s ==============================

```

Покрытие **100%** (требование >= 90% выполнено): все 20 тестов проходят,
непокрытых строк в `lab6/main.py` нет.

## Что считается успешным деплоем

Успешный деплой — это публикация файла `lab6/pages/index.html` на GitHub Pages
workflow-задачей `Deploy to GitHub Pages` после успешного `push` в ветку `lab-06`.
После деплоя страница документации доступна по адресу:

https://danikgrigorenko7-code.github.io/sklad/lab6/ (или аналогичному, в зависимости от настроек Pages репозитория)

Признаки успеха: зелёная задача `test` в Actions, отсутствующие ошибки стадии deploy,
доступность страницы по указанному URL.

## Ссылка на Actions

https://github.com/danikgrigorenko7-code/sklad/actions
# Обновление
