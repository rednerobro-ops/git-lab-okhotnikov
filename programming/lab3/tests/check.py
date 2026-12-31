import os
import subprocess
import sys
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent.parent

CASES = [
    (
        "1\n2\n1\n2\n0.5\n",
        [
            "Ориентация локатора после выполнения команд: З",
            "z = 0.5463",
            "y(0.5) = 1.6466",
        ],
    ),
    (
        "1\n2\n1\n2\n5\n",
        ["y(5) = -6.6021"],
    ),
    (
        "1\n2\n1\n2\n12\n",
        ["y(12) = 1.1473"],
    ),
    (
        "5\n1\n1\n2\n0.5\n",
        ["Ошибка: неверная команда. Допустимы только 1, -1, 2."],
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
