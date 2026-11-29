N = int(input())
Prev = []
Next = []

for _ in range(N):
  p, n = map(int, input().split())
  Prev.append(p)
  Next.append(n)
ans = [0] * N

mark = 0
for i in range(N):
  if Prev[i] == 0:
    mark = i
    break
ans[0] = mark + 1

for j in range(N-1):
  next = Next[mark] - 1
  ans[j + 1] = next + 1
  mark = next

for k in range(N):
  print(ans[k])
