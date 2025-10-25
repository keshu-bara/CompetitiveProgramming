def solve(n,k,a,b,cities):
    #edge cases
    if n == k or (a + 1 <= k and b + 1 <= k):
        return 0

    stx,sty = cities[a]
    endx,endy = cities[b]

    ans = abs(stx-endx) + abs(sty-endy)

    if k <= 1:
        return ans
        

    if a+1 <= k:
        for u , v in cities[0:k]:
            ans = min(ans,(abs(u-endx)+abs(v-endy)))
        return ans
    if b+1 <= k:
        for u ,v in cities[0:k]:
            ans = min(ans,(abs(u-stx) + abs(v-sty)))
        return ans
    
    stmin = float('inf')
    endmin = float('inf')


    for u ,v in cities[0:k]:    
        stdis = abs(stx-u) + abs(v-sty)
        enddis = abs(u-endx) + abs(v - endy)
        dis = stdis + enddis
        if dis <= ans:
            stmin = min(stdis,stmin)
            endmin = min(endmin,enddis)


    return min(ans,stmin+endmin)






t = int(input())

for _ in range(t):
    n , k , a ,b = map(int,input().split())
    cities = []
    for i in range(n):
        u , v = map(int,input().split())
        cities.append((u,v))

    ans = solve(n,k,a-1,b-1,cities)
    print(ans)
