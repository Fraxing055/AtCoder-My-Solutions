N, K, X = map(int, input().split())
A = list(map(int, input().split()))
A.sort(reverse=True)
ans = []

for i in range(K):
  ans.append(str(A[i]))
  if A[i] < X:
    print(-1)
    break
else:
  print("".join(ans))
