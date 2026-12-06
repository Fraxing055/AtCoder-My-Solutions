N, S = map(int, input().split())
A = list(map(int, input().split()))

J = S % sum(A)
cal = 0
if J == 0:
  print("Yes")
  exit()

def count_subarrays(a, K):
  n = len(a)
  ans = False
  r = 0
  cur_sum = 0

  for l in range(n):
    while r < n and cur_sum + a[r] <= K:
      cur_sum += a[r]
      r += 1
    if cur_sum == K:
      ans = True
      break
    if r == l:
      r += 1  
    else:
      cur_sum -= a[l]
  return ans
print("Yes" if count_subarrays(2 * A, J) else "No")
