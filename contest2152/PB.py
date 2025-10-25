def solve(n,rk,ck,rd,cd):
    time_i = max(abs(rk-rd),abs(ck-cd))
    if rk > rd:
        fk = n - 1
    else:
        fk = 0
    if ck > cd:
        fc = n - 1
    else:
        fc = 0

    return(fk,fc)


    
















t = int(input())

for _ in range(t):
    n , rk , ck , rd , cd = map(int, input().split())

    print(solve(n,rk,ck,rd,cd))
