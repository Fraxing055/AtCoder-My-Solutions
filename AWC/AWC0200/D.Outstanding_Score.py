N, K = map(int, input().split())
A = list(map(int, input().split()))
S = sum(A)

ans = 0

for i in range(N):
  if A[i] * (N - 1) >= K * (S - A[i]):
    ans += 1
print(ans)
