from collections import defaultdict

n, t = map(int, input().split())

a = list(map(int, input().split()))

d = defaultdict(set)

for i in range(n):
    for j in range(i + 1, n):
        d[a[i] + a[j]].add( (i + 1, j + 1) )

def find():
    for i in range(n):
        for j in range(i + 1, n):
            if (c := t - a[i] - a[j]) in d:
                for pair in d[c]:
                    new = {i + 1, j + 1} | set(pair)

                    if len(new) == 4:
                        
                        print(*new)
                        return
    print("IMPOSSIBLE")

find()

