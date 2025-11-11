def fun(num):
    if num==1:
        return num
    else:
        print(num)
        num-=1
        return fun(num)
print(fun(5)) 