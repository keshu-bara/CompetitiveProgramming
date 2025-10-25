def solve(n,k,arr):
    arr.sort()

    l = 1
    r = n - 1
    ans = sum(arr)

    prefixs = [0]*n
    suffixs = [0]*n

    p=0
    s=0

    for i in range(n):
        p += arr[i]
        s += arr[n-1-i]

        prefixs[i] = p
        suffixs[n-1-i] = s


    ans = sum(arr)
    fans = float('-inf')

    for end in range(k+1):
        st = (k-end)*2 - 1
        newans = ans
        if end > 0:
            newans -= suffixs[n-end]
        if st > 0:
            newans -= prefixs[st]
        fans = max(fans,newans)

    return fans
        

        
        



        

        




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
    k = int(data[index])
    index += 1

    arr = list(map(int, data[index:index + n]))
    index += n

    ans = solve(n,k,arr)
    results.append(str(ans))

print('\n'.join(results))