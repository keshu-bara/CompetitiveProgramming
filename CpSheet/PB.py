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

    s = data[idx]
    idx += 1

    queries = list(map(int, data[idx:idx + q]))
    idx += q

    for a in queries:
        if 'B' not in s:
            results.append(str(a))
        else:
            pos = 0
            steps = 0
            while a > 0:
                if s[pos] == 'A':
                    l = 0
                    # Count consecutive A's
                    while s[pos] == 'A':
                        pos = (pos + 1) % n
                        l += 1
                        if l == n:  # full cycle of A's
                            break

                    if l >= a:
                        steps += a
                        break
                    else:
                        a -= l
                        steps += l
                else:
                    a //= 2
                    steps += 1
                    pos = (pos + 1) % n

            results.append(str(steps))

print('\n'.join(results))