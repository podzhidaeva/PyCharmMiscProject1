def resheto(n1):
    lst = [True]*n1
    lst[0] = False
    lst[1] = False
    for k in range(2, n):
        if lst[k] :
            for i in range(2*k, n, k):
                lst[i] = False
    for i in range(len(lst)):
        if lst[i] == True:
            print(f"число {i} - простое")
        else:
            print(f"число {i} - составное")
print(resheto(15))