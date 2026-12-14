def num_of_occurences(n, m):
    count = 0
    for i in range(len(n)):
        if m in n[i:len(m)+ i:1]:
            count += 1
    print(count)
print(num_of_occurences("alaskaaa", "alaskaaa"))