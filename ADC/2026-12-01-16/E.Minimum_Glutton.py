N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
A.sort(reverse=True)
B.sort(reverse=True)
ans = N

sumA = 0
for i in range(N):
  sumA += A[i]
  if sumA > X:
    ans = i+1
    break
sumB = 0
for j in range(N):
  sumB += B[j]
  if sumB > Y:
    ans = min(ans, j+1)
    break
print(ans)
