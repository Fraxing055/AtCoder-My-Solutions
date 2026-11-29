N, M = map(int, input().split())
A = list(map(int, input().split()))
A.sort(reverse=True)
ans = 0
i = 0

while True:
  if i < N:
    ans += A[i]
    i += M
  else:
    break
print(ans)
