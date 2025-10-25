import math


def solve(n,c,sides):
    maxs = max(sides)


    l = 1
    r = math.ceil((math.sqrt(c) - maxs)/2)


    while l <= r:
        mid = (l + r)//2

        sum = 0
        for i in range(n):
            s = sides[i] + mid*2
            sum += s*s

        if sum == c:
            return mid
        elif sum < c:
            l = mid + 1
        else:
            r = mid - 1




t = int(input())

for _ in range(t):
    n , c= map(int,input().split())

    sides = list(map(int,input().split()))

    ans = solve(n,c,sides)

    print(ans)



    