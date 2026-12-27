import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    w = m + 1

    # плоское поле, обнесённое стенами, чтобы не проверять границы
    g = bytearray(b'#' * w + b'#'.join(data[2:2 + n]) + b'#' * (w + 1))

    WALL = 35  # ord('#')
    DOT = 46   # ord('.')
    cnt = 0
    pos = g.find(b'.')

    while pos != -1:
        cnt += 1
        g[pos] = WALL
        stack = [pos]
        while stack:
            v = stack.pop()
            for u in (v - 1, v + 1, v - w, v + w):
                if g[u] == DOT:
                    g[u] = WALL
                    stack.append(u)
        pos = g.find(b'.', pos + 1)

    print(cnt)

main()