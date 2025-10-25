def solve(x,y,z):
    while x or y or z:
        x_i = (x&1)
        y_i = (y&1)
        z_i = (z&1)
        x >>= 1
        y >>= 1     
        z >>= 1
        found = False

        for a in [0,1]:
            for b in [0,1]:
                for c in [0,1]:

                    if (a&b) == x_i and (b&c) == y_i and (c&a) == z_i:
                        found = True
                        break
                if found:
                    break
            if found:
                break
            
        if found:
            continue
        else:
            return False

    return True




t = int(input())

for _ in range(t):
    x,y,z = map(int,input().split())

    if solve(x,y,z):
        print("YES")
    else:
        print("NO")