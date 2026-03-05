def onetoten(x):
    if x > 10:
        return
    print(x)
    onetoten(x+1)
onetoten(1)