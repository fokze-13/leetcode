t = int(input())

for _ in range(t):
    s = input()

    if s[-1] == "L":
        print(-1)
        continue

    ans = 1

    for c in reversed(s):
        if c == "S":
            ans += ans + 1
        else:
            ans += 1

    print(ans)
