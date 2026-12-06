from collections import deque

N = int(input())
grid = [list(map(int, input().split())) for _ in range(N)]

dist = [[-1] * N for _ in range(N)]

q = deque([(0, 0)])
dist[0][0] = 0

while q:
  y, x = q.popleft()
  
  if y == N - 1 and x == N - 1:
    print(dist[N-1][N-1] + 1)
    break
  for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
    ny = y + dy
    nx = x + dx
    
    if not (0 <= ny <= N-1 and 0 <= nx <= N-1):
      continue
    if dist[y][x] % 2 == 0:
      if grid[y][x] <= grid[ny][nx]:
        continue
    else:
      if grid[y][x] >= grid[ny][nx]:
        continue
    if dist[ny][nx] != -1:
      continue
    
    dist[ny][nx] = dist[y][x] + 1
    q.append((ny, nx))
else:
  print(-1)
