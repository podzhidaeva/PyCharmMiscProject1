import random
def pi(n):
    dots_in = 0
    for i in range(n):
        x = random.random()
        y = random.random()
        if y**2 + x**2 <= 1:
            dots_in += 1
    return 4*(dots_in/n)
print(pi(7000000))

