t = int(input())
for _ in range(t):
    n = int(input())

    ans = 0

    while n > 2:
        ans += n//3

        n = n - 2*(n//3)

    print(ans)
