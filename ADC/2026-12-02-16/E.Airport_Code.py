S = input()
T = input().lower()
j = 0

for i in range(len(S)):
  if S[i] == T[j]:
    j += 1
  if j == 3:
    print("Yes")
    break
  if T[j] == 'x' and j == 2:
    print("Yes")
    break
else:
  print("No")
