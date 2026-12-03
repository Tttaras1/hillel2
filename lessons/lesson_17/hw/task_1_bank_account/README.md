# Bank Account

This task implements bank accounts, transfers, and transaction history.

## Install test dependencies

From the `pylearn` project root, run:

```sh
python -m pip install -r lessons/lesson_17/hw/python_testing_homework/task_1_bank_account/requirements.txt
```

## Run tests and make a coverage report

```sh
python -m pytest lessons/lesson_17/hw/python_testing_homework/task_1_bank_account/tests \
  --cov=lessons.lesson_17.hw.python_testing_homework.task_1_bank_account.app \
  --cov-report=term-missing \
  --cov-report=xml:lessons/lesson_17/hw/python_testing_homework/task_1_bank_account/coverage.xml
```

The tests use function-scoped fixtures. Each test receives new bank accounts, so one test does not use account state from another test.

## Defects found and fixed

The test module previously used an import path for its old lesson folder. The imports now use the task package path so pytest can find the application after the folder move.
