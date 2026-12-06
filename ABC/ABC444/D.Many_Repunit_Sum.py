N = int(input())
A = list(map(int, input().split()))

M = max(A)
cnt = [0] * (M + 10)

for x in A:
  cnt[x] += 1

for i in range(M, 0, -1):
  cnt[i] += cnt[i + 1]

up = 0
i = 1
while i <= M or up > 0:
  total = cnt[i] + up
  cnt[i] = total % 10
  up = total // 10
  i += 1

ans = [str(cnt[k]) for k in range(i - 1, 0, -1)]
print("".join(ans))
