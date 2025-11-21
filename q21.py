arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]

sq = list(map(lambda x: x * x, arr))
ans = list(filter(lambda x: x % 3 == 0, sq))

print(ans)