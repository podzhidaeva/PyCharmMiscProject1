

def transponirovanyie(matr):
    n = len(matr)
    for i in range(n):
        for j in range(i):
            matr[j][i], matr[i][j] = matr[i][j], matr[j][i]
    for i in range(len(matr)):
        for j in range(len(matr[i])):
            print(matr[i][j], end=' ')
        print()
    return matr
mat = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]

print(transponirovanyie(mat))
def diagonal_1(matr):
    n = len(matr)
    for i in range(n):
        for j in range(n):
            if i == j and i < n // 2:
                matr[i][j], matr[n - 1 - i][n - 1 - j] = matr[n - 1 - i][n - 1 - j], matr[i][j]
    return matr
mat1 = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
print(diagonal_1(mat1))

def diagonal_2(matr):
    n = len(matr)
    for i in range(n):
        for j in range(n):
            if i == j and i < n // 2:
                matr[n - 1 - i][j], matr[i][n - 1 - j] = matr[i][n - 1 - j], matr[n - 1 - i][j]
    return matr
matt = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
print(diagonal_2(matt))

def transponirovanyie(matr):
    n = len(matr)
    for i in range(n):
        for j in range(i):
            matr[j][i], matr[i][j] = matr[i][j], matr[j][i]
    for i in range(len(matr)):
        for j in range(len(matr[i])):
            print(matr[i][j], end=' ')
        print()
    return matr

mat2 = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]

print(transponirovanyie(mat2))

from random import randint
mas = [0] * 3
for i in range(len(mas)):
    mas[i] =[0] * 3
print(mas)
mas [0][1] = 1
print(mas)
for i in range(3):
    for j in range(3):
        print( "%2d" % (mas[i][j]), end = " ")
    print()

for i in range(3):
    for j in range(3):
        mas[i][j] = randint(1, 99)
        if mas[i][j] == max:
            print("%2d" % (mas[i][j]), end=" ")
        print()

for i in range(3):
    for j in range(3):
        mas[i][j] = randint(1, 99)
        mas[i][i], mas[i][-i] = mas[i][-i], mas[i][i]
    print(mas)

def diagonali(matr):
    n = len(matr)
    for i in range(n):
        j_main = n - 1 - i
        j_anti = i
        matr[i][j_main], matr[i][j_anti] = matr[i][j_anti], matr[i][j_main]
    return matr
def sdvig_90(matr):
    ln = (len(matr))
    for i in range(ln // 2):
        for j in range(i, ln - 1 - i):
            n = matr[i][j]
            matr[i][j] = matr[ln - 1 - j][i]
            matr[ln - 1 - j][i] = matr[ln - 1 - i][ln - 1 - j]
            matr[ln - 1 - i][ln - 1 - j] = matr[j][ln - 1 - i]
            matr[j][ln - 1 - i] = n
        for i in range(len(matr)):
            for j in range(len(matr[i])):
                print(matr[i][j], end=' ')
            print()
    return matr
mat67 = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
print(mat67)
print(sdvig_90(mat67))

def sdvig_90_naoborot(matr):
    ln = (len(matr))
    for i in range(ln // 2):
        for j in range(ln - 1 - i):
            n = matr[i][j]
            matr[i][j] = matr[j][ln - 1 - i]
            matr[j][ln - 1 - i] = matr[ln - 1 - i][ln - 1 - j]
            matr[ln - 1 - i][ln - 1 - j] = matr[ln - 1 - j][i]
            matr[ln - 1 - j][i] = n
        for i in range(len(matr)):
            for j in range(len(matr[i])):
                print(matr[i][j], end=' ')
            print()
    return matr
mat67 = [[1, 2, 3],
       [4, 5, 6],
       [7, 8, 9]]
print(mat67)
print(sdvig_90_naoborot(mat67))
print("uwu nya ichinisan")



def kvadrat_spiral(matr, n):
    num = 1
    for l in range(n // 2):
        for j in range(l, n - l):
            matr[l][j] = num
            num += 1
        for i in range(l + 1, n - l):
            matr[i][n - 1 - l] = num
            num += 1
        for j in range(n - 2 - l, l - 1, -1):
            matr[n - 1 - l][j] = num
            num += 1
        for i in range(n - 2 - l, l, -1):
            matr[i][l] = num
            num += 1
    if n % 2 == 1:
        matr[n // 2][n // 2] = num
    for i in range(len(matr)):
        for j in range(len(matr[i])):
            print(matr[i][j], end=' ')
        print()
    return matr
mat52 = [[1, 2, 3],
         [4, 5, 6],
         [7, 8, 9]]
print(mat52)
print(kvadrat_spiral(mat52, 3))
print("uwu nya ichinisan")
def matreshka(n)

