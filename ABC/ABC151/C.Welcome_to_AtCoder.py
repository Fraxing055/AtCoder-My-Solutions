N, M = map(int, input().split())
ACset = set()
WAcount = {}
WAsum = 0

for _ in range(M):
  P, S = map(str, input().split())
  P = int(P)
  if S == "AC":
    if P not in ACset and P in WAcount:
      WAsum += WAcount[P]
    ACset.add(P)
  else:
    if P in ACset:
      continue
    if P not in WAcount:
      WAcount[P] = 1
    else:
      WAcount[P] += 1
print(len(ACset), WAsum)
