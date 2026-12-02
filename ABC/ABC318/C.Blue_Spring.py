N, D, P = map(int, input().split())
F = list(map(int, input().split()))
F.sort(reverse=True)

record = 0
for i in range(0, N, D):
  if sum(F[i:i+D]) < P:
    record = i
    break
else:
  if sum(F[i:]) > P:
    record = N
print(sum(F[record:]) + ((record + D - 1) // D) * P)
