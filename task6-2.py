import random

our_group = ["Антонова", "Атрощенко", "Баркапов", "Безуглова", "Васильева", "Вишневская", "Горбачева", "Григоренко", "Груздева", "Деревицкий"]
other_group = ["Джурабаева", "Калинина", "Каратаева", "Колпакова", "Комарова", "Коробков", "Кудрявцева", "Лаптев", "Ларионов", "Иванов"]
rand_n1 = []
rand_n2 = []

while len(rand_n1) != 5:
    n1 = random.randint(0, 9)
    if our_group[n1] not in rand_n1:
        rand_n1.append(our_group[n1])

while len(rand_n2) != 5:
    n2 = random.randint(0, 9)
    if other_group[n2] not in rand_n2:
        rand_n2.append(other_group[n2])

sport_team = tuple(rand_n1 + rand_n2)

print("Наша группа: ", our_group)
print("Другая группа: ", other_group)
print("Спортивная комманда: ", sport_team)

print("Длина: ", len(sport_team))

sorted_tuple = tuple(sorted(sport_team))

print("Сортировка: ", sorted_tuple)

if "Иванов" in sorted_tuple:
    print("Иванов есть в списке")
    #? в кортеже же уникальный значения, значит максимум 1
    print("Встречался раз: ", sorted_tuple.count("Иванов"))
else:
    print("Иванова нет в кортеже")