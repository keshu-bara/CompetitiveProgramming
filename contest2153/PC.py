from collections import Counter
import sys

input = sys.stdin.readline

def solve(n, arr):
    freq = Counter(arr)
    ans = 0
    cnt = 0
    unpaired = []

    for k, v in freq.items():
        ans += (v // 2) * 2 * k
        cnt += (v // 2) * 2
        if v & 1:
            unpaired.append(k)

    if ans == 0:
        return 0
    
    unpaired.sort(reverse=True)

    for i in range(1,len(unpaired)):
        u = unpaired[i]
        v = unpaired[i-1]
        if (v - u) < ans:
            cnt += 2
            ans += (u+v)
            return ans
        
    for i in range(len(unpaired)):
        u = unpaired[i]
        if u < ans:
            cnt += 1
            ans += u
            return ans
    if cnt <= 2:
        return 0
    return ans


t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    print(solve(n, arr))
