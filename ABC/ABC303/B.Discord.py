N, M = map(int, input().split())
check = [set() for _ in range(N)]

for _ in range(M):
  A = list(map(int, input().split()))
  for i in range(N):
    if i == 0:
      check[A[i] - 1].add(A[i+1])
    elif i == N - 1:
      check[A[i] - 1].add(A[i-1])
    else:
      check[A[i] - 1].add(A[i+1])
      check[A[i] - 1].add(A[i-1])
ans = N * (N - 1)
for i in range(N):
  ans -= len(check[i])
print(ans // 2)
