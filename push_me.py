
def calculate(a, b):
    command = ["+", "-", "*"]
    while True:
        com = input("Введите команду: ")
        if com not in command:
            print("Можно ввести только '+', '-', '*'")
        else:
            break
    if com == "+":
        return a + b

    if com == "-":
        return a - b

    if com == "*":
        return a * b

