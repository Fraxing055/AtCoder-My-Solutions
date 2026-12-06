import sys
from collections import defaultdict
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))

ALL = 0
Diff = defaultdict(int)
for i, a in enumerate(A, start = 1):
  Diff[i] = a

Q = int(input())
for _ in range(Q):
  Query = list(map(int, input().split()))
  if Query[0] == 1:
    ALL = Query[1]
    Diff = defaultdict(int)
  elif Query[0] == 2:
    Diff[Query[1]] += Query[2]
  else:
    print(ALL + Diff[Query[1]])
