def skobki_is_right_1(str):
    count = 0
    for i in str:
        if i == "(":
            count += 1
        if i == ")":
            count -= 1
    if count == 0:
        return True
    else:
        return False
print(skobki_is_right_1("(((((hhuiuytyhjuk)))))"))
