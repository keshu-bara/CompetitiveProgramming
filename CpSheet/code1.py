def solve(s):
    n = len(s)
    map = {}
    ans = 0

    for i in range(len(s)):
        map[s[i]] = map.get(s[i],0) + 1
        ans += len(map)
    return ans



        

        






t = int(input())

for _ in range(t):
    n = int(input())
    word = input()
    print(solve(word))



