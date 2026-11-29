N = int(input())
Q = [tuple(map(int, input().split())) for _ in range(N)]

K = Q[-1][0] - 1 
if K > N - 1:
  print(-1)
  exit()

INF = 10**18
dp = [INF] * (K + 1)
dp[0] = 0

for i in range(N - 1):
  L, P = Q[i]
  if L > K: 
    continue
  for j in range(K - 1, L - 2, -1):
    if dp[j] != INF:
      dp[j + 1] = min(dp[j + 1], dp[j] + P)

if dp[K] == INF:
  print(-1)
else:
  print(dp[K] + Q[-1][1])
