import random

def find2(a:list[int],k:int)->int:
    l=r=0
    n=len(a)
    cnt = 0
    d = set()

    pos = {}

    while r < n:
        d.add(a[r])

        pos[a[r]] = r

        if len(d) > k:
            d.remove(a[l])
            l = pos[a[l]] + 1

        cnt += r - l + 1

        r += 1
    return cnt

def gen_rand_inp():
    digs=[1,2,3]
    m_s=5
    while True:
        l=[random.choice(digs) for _ in range(random.randint(1, m_s))]
        yield l


def find(x: list[int], k:int) -> int:
    cnt = 0
    for l in range(len(x)):
        for r in range(l + 1, len(x) + 1):
            if len(set(x[l:r])) <= k:
                cnt +=1
    return cnt

flag=True
g = gen_rand_inp()

while flag:

    t = next(g)
    for i in range(len(t)):
        if find(t, i) != find2(t, i):
            print((t, i), find(t, i), find2(t, i), sep="\n")
            flag = False
            break
