t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    operations = 0

    max_a = max(a)

    a = set(a)

    min_a = min(a)

    while max_a != min_a:
        max_a -= 1
        if max_a in a:
            operations += 2

    if min_a != 0:
        operations += 1

    print(operations)


    

