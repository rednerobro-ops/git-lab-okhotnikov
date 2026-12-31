import os
import subprocess
import sys
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent

CASES = [
    (
        "5\n3\n2048\n",
        [
            "Второй катет b = 4.0000",
            "Радиус описанной окружности R = 2.5000",
            "Радиус вписанной окружности r = 1.0000",
            "Полных килобайтов: 2 (остаток 0 байт)",
        ],
    ),
    (
        "13\n5\n1025\n",
        [
            "Второй катет b = 12.0000",
            "Радиус описанной окружности R = 6.5000",
            "Радиус вписанной окружности r = 2.0000",
            "Полных килобайтов: 1 (остаток 1 байт)",
        ],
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
        if result.returncode != 0:
            print(f"Пример {number}: программа завершилась с ошибкой")
            print(result.stderr)
            failures += 1
            continue
        missing = [line for line in expected if line not in result.stdout]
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
