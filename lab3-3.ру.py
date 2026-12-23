# -*- coding: cp1251 -*-
from math import *

print('Введите Xbeg, Xend, Dx и Eps')
xb = float(input('Xbeg='))
xe = float(input('Xend='))
dx = float(input('Dx='))
eps = float(input('Eps='))

print("Xbeg={0:7.2f} Xend={1:7.2f}".format(xb, xe))
print(" Dx={0:7.2f} Eps={1:7.5f}".format(dx, eps))

print("+----------+------------+------+")
print("| X | Y | N |")
print("+----------+------------+------+")

xt = xb
while xt <= xe:
    an = -xt # первый член ряда (n=1)
    y = an
    n = 1
    while True:
        # Рекуррентный множитель для перехода от n к n+1
        k = xt * n / (n + 1)
        an = an * k
        y = y + an
        n = n + 1
        if abs(an) < eps:
            break
    print("|{0:8.2f} |{1:10.5f} |{2:5d} |".format(xt, y, n))
    xt += dx

print("+----------+------------+------+")
