n, k = map(int, input().split())

a = list(map(int, input().split()))

d = {}
l = 0

cnt = 0

for r in range(n):
    d[a[r]] = d.get(a[r], 0) + 1

    while len(d) > k:
        d[a[l]] -= 1

        if d[a[l]] == 0:
            del d[a[l]]

        l += 1

    cnt += r - l + 1

print(cnt)
