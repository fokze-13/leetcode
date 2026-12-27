from collections import defaultdict
import heapq

n, m = map(int, input().split())

g = defaultdict(list)

for _ in range(m):
    u, v = map(int, input().split())

    u -= 1
    v -= 1

    g[u].append(v)
    g[v].append(u)

dp = [float("inf")] * n
dp[0] = 0

h = [(0, 0)]
parent = [-1] * n

while h:
    d, u = heapq.heappop(h)

    if d > dp[u]:
        continue

    for v in g[u]:
        if dp[v] > dp[u] + 1:
            dp[v] = dp[u] + 1
            heapq.heappush(h, (dp[v], v))
            parent[v] = u

if dp[-1] >= float("inf"):
    print("IMPOSSIBLE")
else:
    path = []
    end = n - 1

    while end != 0:
        path.append(end + 1)

        end = parent[end]

    path.append(1)
    print(len(path))
    print(*reversed(path))
