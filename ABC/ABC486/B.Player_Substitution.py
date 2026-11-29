N, M = map(int, input().split())
A = list(map(int, input().split()))

for _ in range(M):
  X, Y = map(int, input().split())
  for i in range(N):
    if A[i] == X:
      A[i] = Y
A.sort()
print(*A)
