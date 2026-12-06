N = int(input())
A = list(map(int, input().split()))
ans = []

for i in range(0, N * 7, 7):
  ans.append(sum(A[i : i+7]))
print(*ans)
