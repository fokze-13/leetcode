t = int(input())

for _ in range(t):
    n, s = map(int, input().split())

    if (n * (n + 1) // 2) > s:
        print(-1)
        continue

    offset = (s - (n * (n + 1) // 2)) // n

    a = list(range(1 + offset, n + 1 + offset))
    k = sum(a)

    i = n - 1

    while k < s:
        a[i] += 1
        k += 1

        if i > 0:
            i -= 1
        else:
            i = n - 1

    print(*a)
