# -*- coding: cp1251 -*-
from math import *

print('Введите Xbeg, Xend и Dx')
xb = float(input('Xbeg='))
xe = float(input('Xend='))
dx = float(input('Dx='))

print("Xbeg={0:7.2f} Xend={1:7.2f}".format(xb, xe))
print(" Dx={0:7.2f}".format(dx))

xt = xb

print("+--------------+--------------+")
print("| X | Y |")
print("+--------------+--------------+")

while xt <= xe:
    if xt < -5:
        y = -3
    elif xt >= -5 and xt < -3:
        y = 1.5 * xt + 4.5
    elif xt >= -3 and xt < 3:
        y = sqrt(9 - xt**2)
    elif xt >= 3 and xt < 8:
        y = 0.6 * xt - 1.8
    else:
        y = 3
    
    print("|{0:7.2f} |{1:7.2f} |".format(xt, y))
    xt += dx

print("+--------------+--------------+")
