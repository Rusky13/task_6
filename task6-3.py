import random
import operator

precs = []

for i in range(0, 12):
    n = random.random()
    precs.append(n)

months_to_precs = {
    "Январь": precs[0],
    "Февраль": precs[1],
    "Март": precs[2],
    "Апрель": precs[3],
    "Май": precs[4],
    "Июнь": precs[5],
    "Июль": precs[6],
    "Август": precs[7],
    "Сентябрь": precs[8],
    "Октябрь": precs[9],
    "Ноябрь": precs[10],
    "Декабрь": precs[11],
}

sorted_dict = sorted(months_to_precs.items(), key=operator.itemgetter(1))

print(sorted_dict)