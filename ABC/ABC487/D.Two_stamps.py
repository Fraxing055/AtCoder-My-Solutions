import sys

input = sys.stdin.readline

N, M = map(int, input().split())
S = [tuple(map(int, input().split())) for _ in range(N)]
T = [tuple(map(int, input().split())) for _ in range(M)]

s_min, s_max = min(S), max(S)
t_min, t_max = min(T), max(T)

kr1, kc1 = t_min[0] - s_min[0], t_min[1] - s_min[1]
kr2, kc2 = t_max[0] - s_max[0], t_max[1] - s_max[1]

painted = set()
for r, c in S:
  painted.add((r + kr1, c + kc1))
  painted.add((r + kr2, c + kc2))

if painted == set(T):
  print(2)  
  print(kr1, kc1)
  print(kr2, kc2)
else:
  print(-1)
