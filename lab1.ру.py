# -*- coding: cp1251 -*-
from math import *

x = float(input('Введите значение x='))

if x < -5:
    y = -3
elif x >= -5 and x < -3:
    y = 1.5 * x + 4.5
elif x >= -3 and x < 3:
    y = sqrt(9 - x**2)
elif x >= 3 and x < 8:
    y = 0.6 * x - 1.8
else:
    y = 3

print("X={0:.2f} y={1:.2f}".format(x, y))
