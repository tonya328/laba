# -*- coding: cp1251 -*-
from math import *
from random import *

R = float(input("Введите R = "))

flag = 0
print(" X Y Res")
print("-----------------------")

for n in range(10):
    # Генерируем точки в диапазоне от -2R до 2R
    x = uniform(-2 * R, 2 * R)
    y = uniform(-2 * R, 2 * R)

    flag = 0

    # Верхний полукруг
    if (x >= 0) and (y >= 0) and ((x - R)**2 + y**2 <= R**2):
        flag = 1

    # Левый нижний сектор
    if (x <= 0) and (y <= 0) and ((x + R)**2 + (y + R)**2 <= R**2):
        flag = 1

    print("{0:7.2f} {1:7.2f}".format(x, y), end=" ")
    if flag:
        print("Yes")
    else:
        print("No")
