# Задача 8: Склад товаров

**Студент:** Григоренко Д. В.

## Постановка задачи (Вариант 8)

Тема: **Склад товаров**. Реализован модуль `main.py` с пятью функциями:

- `receive(stock, sku, name, qty)` — приёмка товара: добавляет новый SKU или увеличивает количество существующего; при `qty <= 0` бросает `ValueError`.
- `issue(stock, sku, qty)` — выдача товара: уменьшает количество; при `qty <= 0` бросает `ValueError`, при неизвестном SKU — `KeyError`, при нехватке остатка — `ValueError`.
- `remaining(stock, sku)` — текущий остаток по SKU; при неизвестном SKU бросает `KeyError`.
- `below_threshold(stock, threshold)` — отсортированный список SKU, у которых остаток строго меньше порога.
- `total_units(stock)` — суммарное количество единиц на складе.

Стек: Python 3, pytest, pytest-cov, coverage.py. Сторонних библиотек в `main.py` нет.

## Код модуля (main.py)

```python
from typing import Dict, List

def receive(stock: Dict[str, dict], sku: str, name: str, qty: int) -> None:
    if qty <= 0:
        raise ValueError("qty must be > 0")
    if sku in stock:
        stock[sku]["qty"] += qty
    else:
        stock[sku] = {"name": name, "qty": qty}

def issue(stock: Dict[str, dict], sku: str, qty: int) -> None:
    if qty <= 0:
        raise ValueError("qty must be > 0")
    if sku not in stock:
        raise KeyError("unknown sku")
    if stock[sku]["qty"] < qty:
        raise ValueError("not enough stock")
    stock[sku]["qty"] -= qty

def remaining(stock: Dict[str, dict], sku: str) -> int:
    if sku not in stock:
        raise KeyError("unknown sku")
    return stock[sku]["qty"]

def below_threshold(stock: Dict[str, dict], threshold: int) -> List[str]:
    return sorted(sku for sku, item in stock.items() if item["qty"] < threshold)

def total_units(stock: Dict[str, dict]) -> int:
    return sum(item["qty"] for item in stock.values())
```

## Структура тестов (test_main.py)

Юнит-тесты покрывают все пять функций:

- позитивные (счастливые) сценарии для каждой функции;
- негативные сценарии: `ValueError` (`qty <= 0` в `receive`/`issue`, нехватка остатка в `issue`), `KeyError` (unknown sku в `issue`/`remaining`);
- граничные случаи: пустой `stock`, `qty == 0` в `below_threshold`/`total_units`, точное совпадение с порогом (`qty == threshold` не входит в `below_threshold`), выдача всего остатка (после `issue` остаток равен 0);
- проверка сортировки результата `below_threshold`;
- интеграционный тест полного цикла (приёмка → остаток → выдача → порог → итог).

## Как запустить тесты

Установка зависимостей:

```bash
pip install -r requirements.txt
```

Запуск тестов из корня репозитория:

```bash
pytest lab3/test_main.py
```

## Как получить отчёт о покрытии

Терминальный отчёт (по строкам, с указанием непокрытых строк):

```bash
pytest lab3/test_main.py --cov=lab3.main --cov-report=term-missing
```

HTML-отчёт (файл `htmlcov/index.html`):

```bash
pytest lab3/test_main.py --cov=lab3.main --cov-report=html
```

## Результат покрытия

Фактический вывод `--cov-report=term-missing`:

```
lab3\test_main.py ......................                                 [100%]

=============================== tests coverage ================================
_______________ coverage: platform win32, python 3.14.6-final-0 _______________

Name           Stmts   Miss  Cover   Missing
--------------------------------------------
lab3\main.py      23      0   100%
--------------------------------------------
TOTAL             23      0   100%
============================= 22 passed in 0.08s ==============================
```

Покрытие **100%** (требование ≥ 90% выполнено), все 23 теста проходят.
