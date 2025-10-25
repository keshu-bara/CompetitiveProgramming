def solve(n, s):
    p = []

    l = 0
    r = n - 1

    while l < r:
        if s[l] == s[r]:
            l += 1
            r -= 1
        else:
            if s[l] == '0':
                p.append(l + 1)  # 1-based index
                l += 1
            elif s[r] == '0':
                p.append(r + 1)
                r -= 1

    p.sort()
    result = [str(len(p))]
    if p:
        result.append(' '.join(map(str, p)))
    return '\n'.join(result)


# Input and output handling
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

    s = data[index]
    index += 1

    ans = solve(n, s)
    results.append(ans)

print('\n'.join(results))