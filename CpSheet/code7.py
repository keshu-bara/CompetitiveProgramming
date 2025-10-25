def solve(n,x,arr):
    arr.sort()


    r = min(arr) + x

    l = 1
    h = 1

    while l <= r:
        mid = (l + r)//2
        w = 0
        for i in range(n):
            if mid <= arr[i]:
                break
            else:
                w += mid - arr[i]

        if w <= x:
            h = mid
            l = mid + 1
        else:
            r = mid - 1

    return h

import sys

input = sys.stdin.read
data = input().split()

index = 0
t = int(data[index])  # Read the number of test cases
index += 1

results = []

for _ in range(t):
    n = int(data[index])  # Read the length of array 'a'
    x = int(data[index + 1])  # Read the number of queries
    index += 2

    arr = list(map(int, data[index:index + n]))  # Read elements of array 'a'
    index += n


    ans = solve(n, x,arr)  # ✅ FIXED INDENTATION

    results.append(str(ans))

print('\n'.join(results))




    







        
