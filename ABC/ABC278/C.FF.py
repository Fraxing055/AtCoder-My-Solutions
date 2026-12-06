# 解法1 : 座標圧縮を用いて処理する方法(非推奨)

N, Q = map(int, input().split())
T = []
Query = []
S = set()
S.add(1)
S.add(2)

for _ in range(Q):
  t, a, b = map(int, input().split())
  T.append(t)
  Query.append([a, b])
  S.add(a)
  S.add(b)
S = sorted(S)
D = {v : i for i, v in enumerate(S)}

lst = [set() for _ in range(len(S))]

for i in range(Q):
  if T[i] == 1:
    lst[D[Query[i][1]]].add(D[Query[i][0]])
  elif T[i] == 2:
    if D[Query[i][0]] in lst[D[Query[i][1]]]:
      lst[D[Query[i][1]]].remove(D[Query[i][0]])
  else:
    if D[Query[i][0]] in lst[D[Query[i][1]]] and D[Query[i][1]] in lst[D[Query[i][0]]]:
      print("Yes")
    else:
      print("No")

# 解法2 : setにタプルを放り込んで判定する方法(推奨)

N, Q = map(int, input().split())

Follows = set()

for _ in range(Q):
  T, A, B = map(int, input().split())
  if T == 1:
    Follows.add((A, B))
  elif T == 2:
    if (A, B) in Follows:
      Follows.remove((A, B))
  else:
    if (A, B) in Follows and (B, A) in Follows:
      print("Yes")
    else:
      print("No")
