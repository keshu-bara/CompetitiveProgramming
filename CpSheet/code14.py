def solve(n,a1,a2):

    l = 0
    r = n - 1
    while l < n and a1[l] == a2[l]:
        l += 1

    if l == n:
        return [1,n]

    while r >= 0 and  a1[r] == a2[r]:
        r -= 1

    while r < n-1 and a2[r+1] >= a2[r]:
        r += 1

    while l > 0 and a2[l - 1] <= a2[l] :
        l -= 1

    return [l+1,r+1]



       

    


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

    a1 = list(map(int, data[index:index + n]))
    index += n

    a2 = list(map(int, data[index:index + n]))
    index += n

    

    ans = solve(n,a1,a2)
    results.append(' '.join(map(str,ans)))

print('\n'.join(results))