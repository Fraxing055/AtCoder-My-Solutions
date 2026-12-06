N = int(input())
A = list(map(int, input().split()))
A.sort(reverse=True)
maxA = max(A)

for i in A:
  if i != maxA:
    print(i)
    break
