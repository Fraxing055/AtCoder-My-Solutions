N = int(input())
V = list(map(int, input().split()))

S = V[0]
ans = V[0]

for v in V[1:]:
  S = max(v, S + v)
  ans = max(S, ans)
print(ans)
