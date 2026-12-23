# -*- coding: cp1251 -*-
from math import *

# Функция чтения данных из файла
def ReadData(filename):
    fi = open(filename, "rt")
    line = fi.readline() # Пропустить первую строку-заголовок
    line = fi.readline() # Пропустить вторую строку-заголовок
    n = int(fi.readline())
    mas = []
    for i in range(n):
        mas.append(float(fi.readline()))
    fi.close()
    return n, mas

# Функция поиска минимального элемента
def FindMin(mas, n):
    min_el = mas[0]
    for i in range(1, n):
        if mas[i] < min_el:
            min_el = mas[i]
    return min_el

# Функция суммы между первым и последним положительными
def SumBetweenPos(mas, n):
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
    return sum_pos

# Функция преобразования массива: сначала нули, потом остальные
def Transform(mas, n):
    mas_new = []
    for i in range(n):
        if abs(mas[i]) < 0.000001:
            mas_new.append(mas[i])
    for i in range(n):
        if abs(mas[i]) >= 0.000001:
            mas_new.append(mas[i])
    return mas_new

# Основная программа
n, mas = ReadData("lab4_in.txt")

min_el = FindMin(mas, n)
sum_pos = SumBetweenPos(mas, n)
mas_new = Transform(mas, n)

# Запись результатов в файл
fo = open("lab4_out.txt", "wt")
fo.write("+----------+----------+\n")
fo.write("| X | Y |\n")
fo.write("+----------+----------+\n")
fo.write("Начальное состояние:\n")
for i in range(n):
    fo.write("{0:10.3f}\n".format(mas[i]))
fo.write("Конечное состояние:\n")
for i in range(n):
    fo.write("{0:10.3f}\n".format(mas_new[i]))
fo.write("min={0:7.3f} sum={1:7.3f}\n".format(min_el, sum_pos))
fo.write("+----------+----------+\n")
fo.close()
