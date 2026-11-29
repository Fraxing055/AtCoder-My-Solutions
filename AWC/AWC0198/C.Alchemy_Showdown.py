N, P = map(int, input().split())
A = list(map(int, input().split()))

if N == 1:
  print(A[0])
  exit()

cal = (A[0] * A[1]) % P
if cal == 0:
  print(0)
  exit()

for i in range(2, N):
  cal = (cal * A[i]) % P
  if cal == 0:
    break
print(cal)
