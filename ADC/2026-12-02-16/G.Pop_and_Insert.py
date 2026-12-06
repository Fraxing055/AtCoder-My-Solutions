from collections import Counter

def cal(A, N):
  max0 = 0
  now0 = 0
  max1 = 0
  now1 = 0
  for i in range(N):
    if A[i] == '0':
      now0 += 1
      max1 = max(max1, now1)
      now1 = 0
    else:
      now1 += 1
      max0 = max(max0, now0)
      now0 = 0
    max1 = max(max1, now1)
    max0 = max(max0, now0)
  D = Counter(A)
  Count0 = D['0']
  Count1 = D['1']
  ans0 = (Count0 - max0) * 2 + Count1
  ans1 = (Count1 - max1) * 2 + Count0
  return min(ans0, ans1)

T = int(input())

for _ in range(T):
  N = int(input())
  S = input()
  print(cal(S, N))
