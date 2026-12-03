# Online Store

This task implements an in-memory product repository, cart, order flow, and payment service.

## Run the example

From the `pylearn` project root, run:

```sh
python -m lessons.lesson_17.hw.python_testing_homework.task_2_online_store.app.online_store.main
```

The example shows a successful checkout and a failed payment. It also shows that a failed payment does not reduce stock.

## Install test dependencies

```sh
python -m pip install -r lessons/lesson_17/hw/python_testing_homework/task_2_online_store/requirements.txt
```

## Run tests and make a coverage report

```sh
python -m pytest lessons/lesson_17/hw/python_testing_homework/task_2_online_store/tests \
  --cov=lessons.lesson_17.hw.python_testing_homework.task_2_online_store.app.online_store \
  --cov-report=term-missing \
  --cov-report=html \
  --cov-report=xml:lessons/lesson_17/hw/python_testing_homework/task_2_online_store/coverage.xml
```

Pytest stores the HTML report in `htmlcov/index.html`.

The tests use function-scoped fixtures. Each test receives new products, a new repository, and a new cart. Order tests use a new payment mock. Tests do not depend on state from other tests.

## Defects found and fixed

- Stock decreased before payment. The order service now decreases stock only after payment succeeds.
- A failed payment could leave the cart and stock in an inconsistent state. A failed payment now leaves both unchanged.
- Payment status used a dataclass instead of an enum. Payment and order statuses now use enums.
- Invalid prices could enter an order total. The order service rejects negative and non-numeric prices before payment.
- The payment example paused for 1,500 seconds. The artificial delay was removed.
- Tests previously lived outside the required task folder. They now live in this task's `tests` folder.
