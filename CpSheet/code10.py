def solve(n,x,a,b,c):


    ans = 0
    for i in range(n):
        if x|a[i] == x:
            ans |= a[i]
        else:
            break

    for i in range(n):
        if x|b[i] == x:
            ans |= b[i]
        else:
            break

    for i in range(n):
        if x|c[i] == x:
            ans |= c[i]
        else:
            break
        
    if ans == x:
        return "Yes"
    else:
        return "No"
    
t = int(input())
for _ in range(t):
    n , x = map(int,input().split())
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    c = list(map(int,input().split()))

    ans = solve(n,x,a,b,c)
    print(ans)


    

    


