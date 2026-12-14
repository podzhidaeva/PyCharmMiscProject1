def summ(n):
    summ = 0
    while n > 10:
        summ += n % 10
        n = (n - (n % 10)) // 10
        if n < 10:
            summ += n
            break
    print(summ)
print(summ(111))


def summ(n):
    summ = 0
    str(n)
    for i in n:
        summ += int(i)
    print(summ)
print(summ("20333"))
