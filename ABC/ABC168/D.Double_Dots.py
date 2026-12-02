from collections import deque

N, M = map(int, input().split())
lst = [[] for _ in range(N)]
for _ in range(M):
  A, B = map(int, input().split())
  lst[A-1].append(B)
  lst[B-1].append(A)

parents = [-1] * N
parents[0] = 1
q = deque([1])

while q:
  now = q.popleft()
  for i in lst[now - 1]:
    if parents[i - 1] == -1:
      parents[i - 1] = now
      q.append(i)

if -1 in parents:
  print("No")
else:
  print("Yes")
  for i in range(1, N):
    print(parents[i])
