import itertools

M = int(input())
S1 = input()
S2 = input()
S3 = input()

ans = 10 ** 10

for target in range(10):
  lst = [[] for _ in range(3)]
  for i in range(M):
    if int(S1[i]) == target:
      lst[0].append(i)
  for i in range(M):
    if int(S2[i]) == target:
      lst[1].append(i)
  for i in range(M):
    if int(S3[i]) == target:
      lst[2].append(i)
  if len(lst[0]) == 0 or len(lst[1]) == 0 or len(lst[2]) == 0:
    continue
  for p in itertools.permutations([0, 1, 2]):
    uselst = []
    for k in p:
      if len(uselst) == 0:
        uselst.append(lst[k][0])
      else:
        for q in lst[k]:
          if q > uselst[-1]:
            uselst.append(q)
            break
        else:
          for q in lst[k]:
            if not q + M in uselst:
              uselst.append(q + M)
              break
          else:
            uselst.append(q + 2 * M)
    ans = min(ans, uselst[-1])

print(ans if ans != 10 ** 10 else -1)
  
