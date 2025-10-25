def solve(n,s):
    
    l_cnt = 0
    r_cnt = 0

    if s[0] == '1' and s[n - 1] == '1':
        i = 0
        j = n - 1
        while i < n and s[i] == '1':  # Count '1's from the start
            i += 1
            l_cnt += 1
        while j > i and s[j] == '1':  # Count '1's from the end
            j -= 1
            r_cnt += 1



    ans = l_cnt*(r_cnt + 1)
    
    #calculating max continous ones

    ones = 0
    o = 0
    for i in range(n):
        if s[i] == '1':
            o += 1
        else:
            ones = max(o,ones)
            o = 0

    ones = max(o,ones)
    if ones == n or l_cnt + r_cnt == n:
        return n*n
    for i in range(1,ones+1):
        ans = max(ans,i*(ones+1-i))
    return ans


import sys
input = sys.stdin.read
data = input().split()

index = 0
t = int(data[index])
index += 1

results = []

for _ in range(t):


    s = data[index]
    index += 1
    n = len(s)
    ans = solve(n,s)
    results.append(str(ans))

print('\n'.join(results))