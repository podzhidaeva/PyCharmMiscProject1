def point(y, x, k, b):
    if y == k*x + b:
        str = "точка находится на прямой"
    elif y > k*x + b:
        str = "точка находится выше прямой"
    elif y < k*x + b:
        str = "точка находится ниже прямой"
    return str
print(point(9, 6,3,3))