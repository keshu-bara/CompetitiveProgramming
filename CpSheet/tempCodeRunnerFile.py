
import sys
input = sys.stdin.read
data = input().split()

idx = 0
t = int(data[idx])
idx += 1

results = []

for _ in range(t):
    n = int(data[idx])
    q = int(data[idx + 1])
    idx += 2

    machines = data[idx]
    idx += 1

    queries = list(map(int, data[idx:idx + q]))
    idx += q

    memo = {}

    def steps(a, pos):
        key = (a, pos)
        if a == 0:
            return 0
        if key in memo:
            return memo[key]

        if machines[pos] == 'A':
            new_a = a - 1
        else:
            new_a = a // 2

        next_pos = (pos + 1) % n
        memo[key] = 1 + steps(new_a, next_pos)
        return memo[key]

    for a in queries:
        results.append(str(steps(a, 0)))

print('\n'.join(results))