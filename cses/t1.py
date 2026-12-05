n = int(input())
a = list(map(int, input().split()))

s = []

ans = []

for i in range(n):
    while s and a[s[-1]] >= a[i]:
        s.pop()

    if not s:
        ans.append(0)
    else:
        ans.append(s[-1] + 1)

    s.append(i)

print(*ans)
