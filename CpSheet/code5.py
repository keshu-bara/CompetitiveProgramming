def solve(n,arr):
    ans = max(arr) - min(arr)
    v = 0
    prefix = [0]*n
    for i in range(n):
        v += arr[i]
        prefix[i] = v

    for k in range(2,n//2 + 1):
        if n%k == 0:
            mins = prefix[k-1]
            maxs = prefix[k-1]

            for i in range(k*2 - 1,n,k):
                mins = min(mins,abs(prefix[i] - prefix[i-k]))
                maxs = max(maxs,abs(prefix[i] - prefix[i-k]))

            ans = max(ans,maxs-mins)

    return ans









    return ans



t = int(input())

for _ in range(t):
    n = int(input())

    arr = list(map(int,input().split()))
    print(solve(n,arr))