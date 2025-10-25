def solve(n,arr):

    l = 0
    r = 0
    sum = 0
    ans = float('-inf')

    while r < n:
        if sum < 0:
            l = r
            sum = 0

        if l < r:
            if arr[r]&1 != arr[r-1]&1:
                sum += arr[r]
            else:
                sum = arr[r]
                l = r
        else:
            sum = arr[r]

        ans = max(ans,sum)
        r += 1
    return ans




t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))

    print(solve(n,arr))


        
