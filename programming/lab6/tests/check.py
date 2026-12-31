import os
import subprocess
import sys
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent

CASES = [
    (
        "0.1\n",
        [
            "Количество точек: for - 30, while - 30",
            "Сумма значений y: for - 84.254354, while - 84.254354",
            "Результаты вычислений совпадают.",
        ],
    ),
    (
        "0.5\n",
        [
            "Количество точек: for - 6, while - 6",
            "Сумма значений y: for - 12.987533, while - 12.987533",
            "Результаты вычислений совпадают.",
        ],
    ),
    (
        "abc\n",
        ["Ошибка: шаг должен быть числом."],
    ),
    (
        "-1\n",
        ["Ошибка: шаг должен быть положительным числом."],
    ),
]


def run_program(user_input):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(LAB_DIR / "main.py")],
        input=user_input,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


def main():
    failures = 0
    for number, (user_input, expected) in enumerate(CASES, start=1):
        result = run_program(user_input)
        output = result.stdout + result.stderr
        missing = [line for line in expected if line not in output]
        if missing:
            print(f"Пример {number}: не найдены строки: {missing}")
            failures += 1
        else:
            print(f"Пример {number}: успешно")
    if failures:
        print(f"Провалено проверок: {failures}")
        return 1
    print("Все проверки пройдены.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
