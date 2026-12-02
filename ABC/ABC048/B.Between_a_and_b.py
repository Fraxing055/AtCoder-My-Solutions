def counting(k):
  cal = k // x
  return cal

a, b, x = map(int, input().split())

sup = counting(b)
inf = counting(a-1)
print(sup - inf)
