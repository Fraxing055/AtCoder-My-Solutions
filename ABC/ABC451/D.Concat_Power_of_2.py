N = int(input())

Pows = [str(1 << i) for i in range(30)]

dp = [set() for _ in range(10)]

for p in Pows:
  dp[len(p)].add(p)

for i in range(1, 9):
  for j in dp[i]:
    for k in Pows:
      if i + len(k) <= 9:
        dp[i + len(k)].add(j + k)
ans = sorted(int(s) for k in range(1, 10) for s in dp[k])
print(ans[N - 1])
