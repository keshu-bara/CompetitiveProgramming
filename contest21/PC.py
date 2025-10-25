t = int(input())

for _ in range(t):
    a , b = map(int,input().split())

    if a == b:
        print(0)

    elif a^b <= a:
        print(1)
        print(a^b)

    else:
        positiona = a.bit_length() - 1
        positionb = b.bit_length() - 1

        if positionb > positiona:
            print(-1)

        else:
            if a > b:
                print(2)
                first = 1<<positiona
                second = (a^first)^b
                print(second,first)
            else:
                print(1)
                print(a^b)



        

        
