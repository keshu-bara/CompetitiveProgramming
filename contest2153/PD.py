def solve(arr, i, res, changed, memo):
    n = len(arr)
    if i == n:
        return res

    key = (i, frozenset(changed))
    if key in memo:
        return memo[key]

    prevchange = nextchange = float('inf')

    previ = (i - 1 + n) % n
    nexti = (i + 1) % n

    if previ not in changed:
        newchanged = changed | {previ}
        prev = abs(arr[i] - arr[previ])
        prevchange = solve(arr, i + 1, res + prev, newchanged, memo)

    if nexti not in changed:
        newchanged = changed | {nexti}
        next = abs(arr[i] - arr[nexti])
        nextchange = solve(arr, i + 1, res + next, newchanged, memo)

    memo[key] = min(prevchange, nextchange)
    return memo[key]


t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int,input().split()))

    memo = {}

    print(solve(arr,0,0,set(),memo))