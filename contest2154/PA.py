def solve(n,k,s):
    op = 0
    prevonei = -1


    for i in range(n):
        if s[i] == '1':
            if prevonei != -1 and prevonei  >= i - (k - 1):
                prevonei = i
                continue
            else:
                op += 1
                prevonei = i
    
    return op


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
    k = int(data[index])
    index += 1

    s = data[index]
    index += 1

    ans = solve(n,k,s)
    results.append(str(ans))

print('\n'.join(results))

    
