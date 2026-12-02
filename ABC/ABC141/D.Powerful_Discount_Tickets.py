import heapq

N, M = map(int, input().split())
A = list(map(int, input().split()))
neg_A = [-a for a in A]
heapq.heapify(neg_A)

for _ in range(M):
  cal = -heapq.heappop(neg_A)
  cal //= 2
  heapq.heappush(neg_A, -cal)
print(abs(sum(neg_A)))
