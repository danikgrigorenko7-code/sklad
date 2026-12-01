# Задача 8: Учебный «статус зачёта»

**Студент:** Григоренко Д. В.

## Постановка задачи (Вариант 8)

Тема: учебный «статус зачёта».

Необходимо реализовать и покрыть тестами две функции:

- `grade_status(score)` — возвращает статус зачёта по баллу:
  - `score < 0` или `score > 100` — исключение `ValueError`;
  - `score < 40` — `"fail"`;
  - `40 <= score < 70` — `"pass"`;
  - `score >= 70` — `"excellent"`.
- `can_retake(score, attempts, max_attempts=3)` — можно пересдать, если статус `"fail"`
  и использованные попытки меньше максимального числа попыток.

Стек: Python 3, pytest, pytest-bdd, pytest-cov. Сторонние библиотеки в `main.py` запрещены.

## Тестируемый модуль (`main.py`)

```python
def grade_status(score: float) -> str:
    if score < 0 or score > 100:
        raise ValueError("score must be in [0, 100]")
    if score < 40:
        return "fail"
    if score < 70:
        return "pass"
    return "excellent"


def can_retake(score: float, attempts: int, max_attempts: int = 3) -> bool:
    if grade_status(score) != "fail":
        return False
    return attempts < max_attempts
```

## Структура проекта

```
lab4/
├── main.py                                  # тестируемый модуль
├── test_main.py                             # юнит-тесты pytest
├── requirements.txt                         # зависимости
├── features/
│   ├── grade_status.feature                 # BDD-сценарии для grade_status
│   ├── retake.feature                       # BDD-сценарии для can_retake
│   └── steps/
│       └── grade_steps.py                   # step definitions (pytest-bdd)
└── README.md
```

## Как запустить юнит-тесты

Установка зависимостей:

```bash
pip install -r requirements.txt
```

Запуск из папки `lab4`:

```bash
pytest test_main.py
```

Покрытие из корня репозитория:

```bash
pytest lab4/test_main.py --cov=main --cov-report=term-missing
```

## Как запустить BDD

Шаги (`features/steps/grade_steps.py`) подключаются через `conftest.py` в папке
`features`, сценарии объявлены в `features/test_grade_status_bdd.py`
(декоративный вход `scenarios(...)` для обоих `.feature` файлов).

Запуск из корня репозитория:

```bash
pytest lab4/features
```

Все 7 сценариев Gherkin проходят (4 для `grade_status`, 3 для `can_retake`).

## Как получить отчёт о покрытии

Текстовый отчёт с непокрытыми строками:

```bash
pytest lab4/test_main.py --cov=main --cov-report=term-missing
```

HTML-отчёт (файл `htmlcov/index.html`):

```bash
pytest lab4/test_main.py --cov=main --cov-report=html
```

## Результат покрытия

Фактический вывод `--cov-report=term-missing` (20 тестов, все проходят):

```text
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.12.10-final-0 _______________

Name           Stmts   Miss  Cover   Missing
--------------------------------------------
lab4/main.py      12      0   100%
--------------------------------------------
TOTAL             12      0   100%
============================== 20 passed in 0.06s ==============================
```

Покрытие `main.py` — **100%** (требование ≥ 90% выполнено).

## Red–Green–Refactor (кратко)

Цикл TDD на примере `grade_status`:

- **Red.** Сначала написан тест `test_grade_status_fail_low_score`
  (`assert grade_status(25) == "fail"`), когда функция ещё не реализована —
  тест падает с ошибкой импорта/реализации.
- **Green.** Добавлена минимальная реализация ветки `score < 40 → "fail"` —
  тест проходит. Аналогично добавлены ветки `pass`/`excellent` и проверка
  диапазона под новые красные тесты (`test_grade_status_boundary_*`,
  `test_grade_status_negative_score_raises_value_error`).
- **Refactor.** Для `can_retake` логика определения статуса не дублируется —
  функция переиспользует `grade_status(score) != "fail"` вместо повторной
  проверки `score < 40`. После рефакторинга все 20 юнит-тестов и 7 BDD-сценариев
  остаются зелёными, покрытие — 100%.
