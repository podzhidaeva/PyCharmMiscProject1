def mnozhiteli(g):
    lst = []
    for i in range(2, g):
        while g % i == 0:
            lst.append(i)
            g = g / i
    return lst
g = 15
print(mnozhiteli(g))