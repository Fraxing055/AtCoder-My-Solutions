N, K, X = map(int, input().split())
A = list(map(int, input().split()))
S = 0
right = -1 
ans = 0
count = 0

for i in range(N):
  while right + 1 < N and S < X:
    right += 1
    count += 1
    S += A[right]

  max_len = min(K, N - i)
  if S >= X and count <= max_len:
    ans += max_len - count + 1

  if i <= right:
    S -= A[i]
    count -= 1
  else:
    right = i

print(ans)
