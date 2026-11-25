from itertools import accumulate

n, q = map(int, input().split())

f = []

for i in range(n):
    f.append(list(map(lambda x: 1 if x == '*' else 0, input())))

pref = [[0] * (n + 1)]

for i in range(n):
    pref.append([0] + list(accumulate(f[i])))

    for j in range(1, n + 1):
        pref[-1][j] += pref[-2][j]


for _ in range(q):
    i1, j1, i2, j2 = map(int, input().split())

    print(pref[i2][j2] - pref[i1 - 1][j2] - pref[i2][j1 - 1] + pref[i1 - 1][j1 - 1])
