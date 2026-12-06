import sys

inp = iter(map(int, sys.stdin.buffer.read().split()))

n = next(inp)

mods = [0 for _ in range(n)]
mods[0] = 1

acc = 0
cnt = 0

for i in range(n):
    acc += next(inp)

    mod_n = acc % n

    cnt += mods[mod_n]
    mods[mod_n] += 1

sys.stdout.write(str(cnt))

