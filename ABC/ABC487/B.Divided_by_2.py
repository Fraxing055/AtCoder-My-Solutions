A, B = map(int, input().split())

S = A

if B >= 2 * A:
  print(-1)
  exit()

i = 0
while True:
  if S >= B:
    print(i + 1)
    break
  i += 1
  S += A / (2 ** i)
