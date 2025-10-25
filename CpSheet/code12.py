def solve(n,a,b):
    a.sort()
    b.sort()

    ans = 1
    previdx = n - 1
    prevv = 0
    MOD = 10**9 + 7
    

    for i in range(n-1,-1,-1):
        j = previdx

        while j >= 0 and a[j] > b[i]:
            j -= 1
            prevv += 1
        previdx = j
        ans = ans * prevv % MOD
        prevv -= 1
        if ans == 0:
            return 0
        
    return ans



import sys
input = sys.stdin.read
data = input().split()

index = 0
t = int(data[index])
index += 1

results = []

for _ in range(t):
    n = int(data[index])
    index += 1

    a = list(map(int, data[index:index + n]))
    index += n
    b = list(map(int, data[index:index + n]))
    index += n

    ans = solve(n,a,b)
    results.append(str(ans))

print('\n'.join(results))

        

        
                

