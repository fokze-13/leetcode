# import sys
#
#
# def main():
#     inp = sys.stdin.buffer.read().split()
#
#     n = int(inp[0])
#
#     q = []
#
#     for i in range(n):
#         l, r = int(inp[2 * i + 1]), int(inp[2 * i + 2])
#
#         q.append((l, -1, i))
#         q.append((r, 1, i))
#
#     q.sort()
#
#     occ = [0] * n
#     free = list(range(n, 0, -1))
#
#     ans = ['0'] * n
#
#     mx = 1
#
#     for p, e, i in q:
#         if -e == 1:
#             room = free.pop()
#             occ[i] = room
#
#         else:
#             room = occ[i]
#
#             ans[i] = str(room)
#             occ[i] = 0
#
#             free.append(room)
#
#         mx = max(mx, n - len(free))
#
#     sys.stdout.write(str(mx) + '\n' + " ".join(ans))
#
# main()
import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    SH = 18                      # 2^18 > 2*10^5, индекс влезает в младшие биты
    ev = [0] * (2 * n)
    for i in range(n):
        a = int(data[2 * i + 1]); b = int(data[2 * i + 2])
        ev[2 * i]     = ((2 * a) << SH) | i      # заезд (чётный ключ)
        ev[2 * i + 1] = ((2 * b + 1) << SH) | i  # выезд (нечётный — после заездов того же дня)
    ev.sort()

    mask = (1 << SH) - 1
    ans = [0] * n
    free = []
    k = 0
    for x in ev:
        i = x & mask
        if (x >> SH) & 1:        # выезд
            free.append(ans[i])
        elif free:               # заезд, есть освободившаяся комната
            ans[i] = free.pop()
        else:                    # заезд, нужна новая комната
            k += 1
            ans[i] = k

    sys.stdout.write(str(k) + '\n' + ' '.join(map(str, ans)) + '\n')

main()