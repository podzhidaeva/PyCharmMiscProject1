def perrevoood_v_2(n, k):
    lst = []
    if n == 0:
        return 0
    if k == 1:
        for i in range(n):
            lst.append(1)
        return lst
    while n > 0:
        lst.append(n%k)
        n = n // k
        print(n)
    return lst[::-1]

print(perrevoood_v_2(0, 1))