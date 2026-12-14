def is_simple(n):
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
n = 9
print(is_simple(n))

def find_nearest_simple_number(h):
    while not is_simple(h):
        h += 1
    return h
print(find_nearest_simple_number(4))






