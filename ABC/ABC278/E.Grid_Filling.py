import sys
from collections import defaultdict
input = sys.stdin.readline

H, W, N, h, w = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]

Dic = defaultdict(int)

for x in range(H):
  for y in range(W):
    Dic[A[x][y]] += 1

for k in range(H - h + 1):
  cnt = Dic.copy()
  kinds = len(Dic)

  for r in range(k, k + h):
    for c in range(w):
      v = A[r][c]
      cnt[v] -= 1
      if cnt[v] == 0:
        kinds -= 1
  ans_row = [kinds]

  for l in range(W - w):
    for r in range(k, k + h):
      v_in = A[r][l]
      if cnt[v_in] == 0:
        kinds += 1
      cnt[v_in] += 1

      v_out = A[r][l + w]
      cnt[v_out] -= 1
      if cnt[v_out] == 0:
        kinds -= 1
    ans_row.append(kinds)

  print(*ans_row)
