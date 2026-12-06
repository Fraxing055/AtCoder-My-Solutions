N = int(input())
A = list(map(int, input().split()))
A.sort(reverse=True)
cand = [A[0], A[0] + A[-1]]
ans = []

for T in cand:
  i = 0
  j = N - 1
  while True:
    if i > j:
      ans.append(T)
      break
    if A[i] == T:
      i += 1
    elif A[i] + A[j] == T and i != j:
      i += 1
      j -= 1
    else:
      break

print(*ans)
