lst = list(map(int, input().split()))
lst.sort(reverse=True)
print(100 * lst[0] + 10 * lst[1] + lst[2])
