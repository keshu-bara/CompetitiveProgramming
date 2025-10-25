def solve(n, x, a, b):
    prev = float('inf')
    for i in range(x):
        if b[i] >= prev:
            continue
        for j in range(n):
            v = 1 << b[i]
            if a[j] % v == 0:
                a[j] = a[j] + (v // 2)
        prev = b[i]
    return a
import sys

input = sys.stdin.read
data = input().split()

index = 0
t = int(data[index])  # Read the number of test cases
index += 1

results = []

for _ in range(t):
    n = int(data[index])  # Read the length of array 'a'
    q = int(data[index + 1])  # Read the number of queries
    index += 2

    a = list(map(int, data[index:index + n]))  # Read elements of array 'a'
    index += n

    x = list(map(int, data[index:index + q]))  # Read elements of array 'x'
    index += q

    prev = 31  # Initialize 'prev' to 31, which is greater than any possible x[i]

    ans = solve(n, q, a, x)  # ✅ FIXED INDENTATION

    results.append(' '.join(map(str, ans)))

print('\n'.join(results))


