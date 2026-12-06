from collections import Counter

N = int(input())
A = list(map(int, input().split()))
D = Counter(A)
All = N

ans = 0

for i in D:
  All -= D[i]
  M = D[i]
  ans += (M * (M - 1) * All)// 2 
  All += D[i]
print(ans)
