A = int(input())
N = int(input())

def is_pal_base_a(x, a):
  digits = []
  while x > 0:
    digits.append(x % a)
    x //= a
  return digits == digits[::-1]

ans = 0
for half in range(1, 10**6):
  s = str(half)
  for p_str in (s + s[:-1][::-1], s + s[::-1]):
    p = int(p_str)
    if p <= N and is_pal_base_a(p, A):
      ans += p

print(ans)
