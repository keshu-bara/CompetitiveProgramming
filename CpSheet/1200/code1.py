def solve(n, a, b, c, modes, i, ans, memo):
    if i >= n:
        return ans if sum(modes) == 3 else 0

    key = (i, tuple(modes))
    if key in memo:
        return memo[key]

    max_ans = 0

    for idx, arr in enumerate([a, b, c]):
        new_modes = modes.copy()
        new_modes[idx] = 1
        max_ans = max(max_ans, solve(n, a, b, c, new_modes, i+1, ans + arr[i], memo))

    memo[key] = max_ans
    return max_ans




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

    
    c = list(map(int, data[index:index + n]))
    index += n


    

    ans = solve(n,a,b,c,[0,0,0],0,0,{})
    results.append(str(ans))

print('\n'.join(results))