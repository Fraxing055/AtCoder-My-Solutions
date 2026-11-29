N, K = map(int, input().split())
S = input()
ans = 0

for i in range(K):
  check = False
  for j in range(i, N, K):
    if S[j] == 'o':
      if check == False:
        check = True
    elif S[j] == '.':
      if check == True:
        ans += 1
        check = False
  if check == True:
    ans += 1
print(ans)
