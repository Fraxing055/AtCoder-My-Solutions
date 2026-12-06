lst = [list(map(int, input().split())) for _ in range(3)]

A = (lst[0][0] - lst[1][0]) ** 2 + (lst[0][1] - lst[1][1]) ** 2
B = (lst[1][0] - lst[2][0]) ** 2 + (lst[1][1] - lst[2][1]) ** 2
C = (lst[2][0] - lst[0][0]) ** 2 + (lst[2][1] - lst[0][1]) ** 2

if A + B == C or B + C == A or A + C == B:
  print("Yes")
else:
  print("No")
