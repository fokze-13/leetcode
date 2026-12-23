t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    mx = max(a)

    if mx in (a[0], a[-1]):
        print(mx - 1)
    else:
        print(mx - 2)
