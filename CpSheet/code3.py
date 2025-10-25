def solve(n,arr):
    prefixs = [0]*n
    newarr = sorted(arr)

    ans = [0]*n
    ans[-1] = n - 1
    s = 0

    map = {newarr[-1]:n-1}

    for i in range(len(newarr)):
        s += newarr[i]
        prefixs[i] = s


    for i in range(len(newarr)-2,-1,-1):
        if prefixs[i] >= newarr[i+1]:
            ans[i] = ans[i+1]
            
        else:
            ans[i] = i
        map[newarr[i]] =  ans[i]

    for i in range(len(arr)):
        ans[i] = map[arr[i]]

    
        

    return ans





t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    ans = solve(n,arr)

    print(' '.join(map(str, ans)))
    


    
