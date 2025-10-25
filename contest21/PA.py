def solve(n, arr):
    maxavg = float('-inf')

    for i in range(n):
        total = 0
        for j in range(i, n):
            total += arr[j]
            length = j - i + 1
            avg = total // length
            maxavg = max(maxavg, avg)

    return maxavg

    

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