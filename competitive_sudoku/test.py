streetno = {}
streetno[1] = '111'
streetno[2] = '333'
lm = [i[1] for i in streetno.values()]
if streetno:
    print(lm)


def f(a):
    a = a
    while a < 10:
        a = a * 2
    return a, 2


c, d = f(2)
print(c)
print(len(None))
