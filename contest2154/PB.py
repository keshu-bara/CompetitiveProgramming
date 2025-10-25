#first increaseing every even position with max

def solve(n, arr):
    maxp = arr[0]
    maxprefix = [maxp]*n
    op = 0

    for i in range(1,n):
        maxp = max(arr[i],maxp)
        maxprefix[i] = maxp


    for i in range(1,n,2):
        arr[i] = maxprefix[i]

    if arr[0] >= arr[1]:
        op += (arr[0] - arr[1]) + 1

    for i in range(2,n,2):
        if i != n-1 and arr[i] >= min(arr[i-1],arr[i+1]):
            op += arr[i] - min(arr[i-1],arr[i+1]) + 1
        elif i == n-1 and arr[i] >= arr[i-1]:
            op += arr[i] - arr[i-1] + 1
            

    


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

    arr = list(map(int, data[index:index + n]))
    index += n

    ans = solve(n, arr)
    results.append(str(ans))

print('\n'.join(results))