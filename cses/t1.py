import sys

def main():
    inp = sys.stdin.buffer.read().split()

    n = int(inp[0])

    q = []

    for i in range(n):
        l, r = int(inp[2 * i + 1]), int(inp[2 * i + 2])

        q.append((l, -1, i))
        q.append((r, 1, i))

    q.sort()

    occ = [0] * n
    free = list(range(n, 0, -1))

    ans = [0] * n

    mx = 1

    for p, e, i in q:
        if -e == 1:
            room = free.pop()
            occ[i] = room

        else:
            room = occ[i]

            ans[i] = room
            occ[i] = 0

            free.append(room)

        mx = max(mx, n - len(free))

    sys.stdout.write(str(mx) + '\n' + " ".join(map(str, ans)))


main()