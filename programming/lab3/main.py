import math

print("Задание 1. Ориентация локатора")
print("Команды: 1 - поворот направо (90°), -1 - поворот налево (90°), 2 - поворот на 180°")
print("Исходная ориентация локатора: С (север)")

try:
    n1 = int(input("Введите первую команду N1: "))
    n2 = int(input("Введите вторую команду N2: "))
except ValueError:
    print("Ошибка: команда должна быть целым числом (1, -1 или 2).")
else:
    commands = {1: 1, -1: -1, 2: 2}
    sides = ["С", "В", "Ю", "З"]
    if n1 not in commands or n2 not in commands:
        print("Ошибка: неверная команда. Допустимы только 1, -1, 2.")
    else:
        turn = commands[n1] + commands[n2]
        side = sides[turn % 4]
        print(f"Ориентация локатора после выполнения команд: {side}")

print()
print("Задание 2. Вычисление значения функции y(x)")
a = float(input("Введите a: "))
b = float(input("Введите b: "))
x = float(input("Введите x: "))

z = math.tan(b * x * x)

if x <= a:
    y = math.exp(a * x) - 3.5 * math.cos(z + b * x) ** 2
elif x <= b ** 3.5:
    y = a + math.log(abs(a + b * x)) - 2 * x
else:
    y = a + math.cos(a + b * x * z) ** 3.5

print(f"z = {z:.4f}")
print(f"y({x:g}) = {y:.4f}")
