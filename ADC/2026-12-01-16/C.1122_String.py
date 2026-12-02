from collections import Counter

S = list(input())
count = Counter(S)

if len(S) % 2 != 0:
  print("No")
  exit()
for i in range(0, len(S), 2):
  if S[i] != S[i+1]:
    print("No")
    exit()
for c in count:
  if count[c] != 2:
    print("No")
    exit()
print("Yes")
