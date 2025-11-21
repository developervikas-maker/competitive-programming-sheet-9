def fun(a):
    return a % 2 == 0

sequence = [10, 15.5, 22, 33, 40.0, 55, 60]
filtered = list(filter(fun, sequence))
print(filtered)