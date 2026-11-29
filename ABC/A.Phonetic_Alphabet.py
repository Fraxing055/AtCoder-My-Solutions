N = int(input())
S = input()
lst = []

for i in range(N):
  if S[i] == 'A':
    lst.append("Alpha")
  elif S[i] == 'B':
    lst.append("Bravo")
  else:
    lst.append("Charlie")
print(*lst)
