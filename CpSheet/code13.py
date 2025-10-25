import math
def solve(n,a):
    ans = 0

    for i in range(n//2):
        ans = math.gcd(ans,abs(a[i]- a[n-1-i]))

    return ans

t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))

    ans = solve(n,a)

    print(ans)