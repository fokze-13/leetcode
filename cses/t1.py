from itertools import accumulate

n = int(input())
a = []
d = []

for _ in range(n):
    l, r = map(int, input().split())

    a.append(l)
    d.append(r)

a.sort()

r = sum(accumulate(a))
d_s = sum(d)

print(d_s - r)
