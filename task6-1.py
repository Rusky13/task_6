import random

numbers = []

for i in range(0, 5):
    num = random.randint(0, 10)
    numbers.append(num)

n = int(input("Введите число: "))

if n in numbers:
    print("Поздравляю, Вы угадали число!")
else:
    print("Нет такого числа!")