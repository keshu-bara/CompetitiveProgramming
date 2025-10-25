def solve(n,k,A,B):
    ans = A[0] + (k-1)*B[0]

    prefixs = [0]*n
    v = 0
    for i in range(n):
        v += A[i]
        prefixs[i] = v

    maxprefix = [-1]*n
    v = B[0]

    for i in range(n):
        if B[i] > v:
            v = B[i]
        maxprefix[i] = v

    for i in range(0,n):
        l = k - 1 - i
        ans = max(ans,prefixs[i] + l*maxprefix[i])
        if l == 0:
            return ans

        

    return ans


t = int(input())
for _ in range(t):
    n , k  = map(int,input().split())
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))

    print(solve(n,k,a,b))
    




    







