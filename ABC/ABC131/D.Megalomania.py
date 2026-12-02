N = int(input())
lst = []
for _ in range(N):
  lst.append(list(map(int, input().split())))
lst = sorted(lst, key = lambda x : (x[1], x[0]))

S = 0
for i in range(N):
  S += lst[i][0]
  if S > lst[i][1]:
    print("No")
    break
else:
  print("Yes")
