N, C = map(int, input().split())
A = []
for _ in range(N):
  A.append(int(input()) - C)

ans = A[0]
now = A[0]
for i in range(1, N):
  now = max(now + A[i], A[i])
  ans = max(ans, now)
print(max(0, ans))  
