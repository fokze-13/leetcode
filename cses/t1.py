# import sys
#
#
# def main():
#     inp = sys.stdin.buffer.read().split()
#     INF = 10 ** 9
#
#     n = int(inp[0])
#
#     l = [(int(inp[2 * i + 1]), int(inp[2 * i + 2]), i) for i in range(n)]
#
#     l.sort(key=lambda x: (x[0], -x[1]))
#
#     suff_min = [INF] * (n + 1)
#
#     for i in range(n - 1, -1, -1):
#         suff_min[i] = min(suff_min[i + 1], l[i][1])
#
#     res1 = ['0'] * n
#
#     for j in range(n - 1):
#         a, b, i = l[j]
#
#         if suff_min[j + 1] <= b:
#             res1[i] = '1'
#
#     pref_max = [0] * (n + 1)
#
#     for i in range(1, n + 1):
#         pref_max[i] = max(l[i - 1][1], pref_max[i - 1])
#
#     res2 = ['0'] * n
#
#     for j in range(n - 1, 0, -1):
#         a, b, i = l[j]
#
#         if pref_max[j] >= b:
#             res2[i] = '1'
#
#     sys.stdout.write(" ".join(res1) + "\n" + " ".join(res2))
#
# main()

import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    L = list(map(int, data[1:2*n+1:2]))
    R = list(map(int, data[2:2*n+2:2]))

    # сжатие правых концов
    vals = sorted(set(R))
    rank = {v: i + 1 for i, v in enumerate(vals)}
    m = len(vals)
    rk = [rank[r] for r in R]

    # сортировка: l по возрастанию, при равных l — r по убыванию
    order = sorted(range(n), key=lambda i: (L[i], -R[i]))

    contains = [0] * n      # сколько отрезков содержит i-й
    contained = [0] * n     # во сколько отрезков вложен i-й

    # проход слева направо: кто содержит меня
    # все предыдущие имеют l <= моего; нужны те, у кого r >= моего
    tree = [0] * (m + 1)
    for cnt, i in enumerate(order):
        k = rk[i] - 1
        s = 0
        while k > 0:            # сколько предыдущих с r < моего
            s += tree[k]
            k &= k - 1
        contained[i] = cnt - s
        k = rk[i]
        while k <= m:
            tree[k] += 1
            k += k & -k

    # проход справа налево: кого содержу я
    # все последующие имеют l >= моего; нужны те, у кого r <= моего
    tree = [0] * (m + 1)
    for i in reversed(order):
        k = rk[i]
        s = 0
        while k > 0:
            s += tree[k]
            k &= k - 1
        contains[i] = s
        k = rk[i]
        while k <= m:
            tree[k] += 1
            k += k & -k

    sys.stdout.write(' '.join(map(str, contains)) + '\n' +
                     ' '.join(map(str, contained)) + '\n')

main()
