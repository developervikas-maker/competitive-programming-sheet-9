maxOfThree = lambda a, b, c: a if a > b and a > c else (b if b > c else c)
print(maxOfThree(5, 8, 3))