# -*- coding: cp1251 -*-
from math import *
from random import *

n = int(input("Элементов в массиве (N<=30) N: "))
if n > 30:
    n = 30
elif n < 5:
    n = 5

# Генерация массива и вывод
print("Начальное состояние")
mas = []
for i in range(n):
    mas.append(uniform(-5, 5))
    print("{0:7.3f}".format(mas[i]), end=" ")
print()

# 1. Поиск минимального элемента
min_el = mas[0]
for i in range(1, n):
    if mas[i] < min_el:
        min_el = mas[i]

# 2. Сумма между первым и последним положительными элементами
first_pos = -1
last_pos = -1
for i in range(n):
    if mas[i] > 0:
        if first_pos == -1:
            first_pos = i
        last_pos = i

sum_pos = 0.0
if first_pos != -1 and last_pos != -1 and first_pos < last_pos:
    for i in range(first_pos + 1, last_pos):
        sum_pos += mas[i]
else:
    sum_pos = 0.0

# 3. Преобразование: сначала нули, потом остальные
# (алгоритм сжатия по методичке)
mas_new = []
# Сначала добавляем все нули
for i in range(n):
    if abs(mas[i]) < 0.000001: # считаем нулём (с точностью float)
        mas_new.append(mas[i])
# Затем все остальные
for i in range(n):
    if abs(mas[i]) >= 0.000001:
        mas_new.append(mas[i])

mas = mas_new

# Вывод результата
print("Конечное состояние")
for i in range(n):
    print("{0:7.3f}".format(mas[i]), end=" ")
print()
print("min={0:7.3f} sum={1:7.3f}".format(min_el, sum_pos))
