n, k = map(int, input().split())
a = list(map(int, input().split()))

def check(g: int) -> bool:
    return sum(g // i for i in a) >= k


l = 0
r = 10**18

mid = (l + r) // 2

while r - l > 1:
    if check(mid):
        r = mid
    else:
        l = mid

    mid = (l + r) // 2

print(r)
