print("Калькулятор")

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))

print("Выберите операцию:")
print("+  - сложение")
print("-  - вычитание")
print("*  - умножение")
print("/  - деление")

op = input("Введите знак операции: ")

if op == "+":
    print("Ответ:", a + b)
elif op == "-":
    print("Ответ:", a - b)
elif op == "*":
    print("Ответ:", a * b)
elif op == "/":
    if b != 0:
        print("Ответ:", a / b)
    else:
        print("Ошибка: деление на ноль!")
else:
    print("Неизвестная операция")
