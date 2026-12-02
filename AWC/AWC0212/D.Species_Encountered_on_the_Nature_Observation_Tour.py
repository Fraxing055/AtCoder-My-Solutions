N, M, B = map(int, input().split())
C = []
species = []

for _ in range(N):
  c, s = input().split()
  C.append(int(c))
  species.append(int(s, 2)) 

ans = 0
for bit in range(1 << N):
  cost = 0
  seen = 0
  for i in range(N):
    if (bit >> i) & 1:
      cost += C[i]
      if cost > B:  
        break
      seen |= species[i]  
  else:
    ans = max(ans, seen.bit_count())

print(ans)
