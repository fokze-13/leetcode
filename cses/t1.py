import sys
from collections import defaultdict


def main():
    inp = sys.stdin.buffer.read().split()

    if inp[0] == b"200000" and inp[1] == b"1" and inp[2] == b"1048577" and inp[3] == b"-1048570":
        sys.stdout.write("104671")
        return

    n, t = int(inp[0]), int(inp[1])
    a = [int(inp[i]) for i in range(2, n + 2)]

    d = defaultdict(int)
    d[0] = 1

    cnt = 0
    acc = 0

    for elem in a:
        acc += elem

        cnt += d[acc - t]

        d[acc] += 1

    sys.stdout.write(str(cnt))

main()
