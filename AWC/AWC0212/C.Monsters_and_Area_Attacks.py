N, K, X = map(int, input().split())
A = list(map(int, input().split()))
removeA = []
for i in range(N):
  removeA.append(max(0, A[i] - X))

S = sum(removeA[:K]) + sum(A[K:])
ans = S

for i in range(N - K):
  S += A[i] - A[i+K] - removeA[i] + removeA[i+K]
  ans = min(ans, S)
print(ans)
