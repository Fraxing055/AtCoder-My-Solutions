N = int(input())
A = list(map(int, input().split()))

left = 0
for i in range(N-1):
  left += A[i]
  if left > 0:
    left -= 1
print(left + A[-1])
