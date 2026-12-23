# -*- coding: cp1251 -*-
import numpy as np

def MakeMatr(n, m, a, b):
    """Инициализация целочисленной матрицы n x m случайными числами [a, b]"""
    Matr = np.random.randint(a, b + 1, size=(n, m))
    return Matr

def PrintMatr(Matr):
    """Печать матрицы"""
    nRow, nCol = Matr.shape
    for Row in range(nRow):
        for Col in range(nCol):
            print("{0:5d}".format(Matr[Row][Col]), end=" ")
        print()
    print()

def SumNegRows(Matr):
    """Сумма элементов в строках, где есть хотя бы один отрицательный элемент"""
    nRow, nCol = Matr.shape
    total_sum = 0
    for i in range(nRow):
        has_neg = False
        row_sum = 0
        for j in range(nCol):
            row_sum += Matr[i][j]
            if Matr[i][j] < 0:
                has_neg = True
        if has_neg:
            total_sum += row_sum
    return total_sum

def SaddlePoints(Matr):
    """Поиск седловых точек: мин в строке и макс в столбце"""
    nRow, nCol = Matr.shape
    result = []
    for i in range(nRow):
        # Находим минимум в строке i
        min_row = Matr[i][0]
        for j in range(1, nCol):
            if Matr[i][j] < min_row:
                min_row = Matr[i][j]
        
        # Для всех элементов, равных min_row, проверяем максимум в столбце
        for j in range(nCol):
            if Matr[i][j] == min_row:
                # Проверяем, является ли элемент максимальным в столбце j
                is_max_col = True
                for k in range(nRow):
                    if Matr[k][j] > Matr[i][j]:
                        is_max_col = False
                        break
                if is_max_col:
                    result.append((i, j))
    return result

# Основная программа
n = int(input("Введите количество строк (N): "))
m = int(input("Введите количество столбцов (M): "))

print("Исходная матрица:")
MyMatr = MakeMatr(n, m, -5, 5)
PrintMatr(MyMatr)

sum_neg_rows = SumNegRows(MyMatr)
print("Сумма элементов в строках с отрицательными элементами:", sum_neg_rows)

saddles = SaddlePoints(MyMatr)
if saddles:
    print("Седловые точки (строка, столбец):")
    for (i, j) in saddles:
        print("({0}, {1}) — значение {2}".format(i, j, MyMatr[i][j]))
else:
    print("Седловых точек нет.")
