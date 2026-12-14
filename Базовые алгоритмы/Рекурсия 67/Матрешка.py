def matreshka(n):
    if n == 1:
        print("Матрешка")
    else:
        print("Верх матрешки", n)
        matreshka(n-1)
        print("Низ матрешки", n)
print(matreshka(5))

def vivod(n):
    if n == 1:
        print(n)
    else:
        vivod(n-1)
        print(n)
print(vivod(9))

def summa(n):
    summ = 0
    if n == 1:
        return 1
    else:
        vivod(n-1)
        return n + summa(n-1)
print(summa(9))

def fibonachii(n):
    summ = 0
    if n == 1:
        return 1
    else:
        vivod(n-1)
        return n + summa(n-1)
print(summa(9))
