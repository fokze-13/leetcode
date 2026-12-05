n, t = map(int, input().split())
a = list(map(int, input().split()))

l = 0
r = 0

cnt = 0
s = 0

while r < n:
    if s == t:
        cnt += 1

        s += a[r]
        r += 1
    elif s < t:
        s += a[r]

        r += 1
    else:
        s -= a[l]

        l += 1

for i in range(l, n):
    s -= a[i]

    if s == t:
        cnt += 1
        break

print(cnt)
