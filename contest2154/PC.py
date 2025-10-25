import sys
input = sys.stdin.readline

# Constants and macros
N = 200000
lp = [0] * (N + 1)

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))  # read but unused

    fr1 = {}

    # same as: for (i=0; i<n; i++)
    for i in range(n):
        s = set()
        t = a[i]
        while t > 1:
            s.add(lp[t])
            t //= lp[t]
        for x in s:
            fr1[x] = fr1.get(x, 0) + 1

    # check if any prime factor occurs more than once
    for x, cnt in fr1.items():
        if cnt > 1:
            print(0)
            return

    # check for cost 1
    for i in range(n):
        s = set()
        t = a[i] + 1
        while t > 1:
            s.add(lp[t])
            t //= lp[t]
        for x in s:
            if x in fr1:
                print(1)
                return

    # otherwise cost 2
    print(2)

def main():
    sys.setrecursionlimit(1 << 25)
    t = int(input())

    # Build lp[] same way as in C++
    for i in range(2, N + 1):
        if lp[i] == 0:
            j = 1
            while i * j <= N:
                lp[i * j] = i
                j += 1

    for _ in range(t):
        solve()

if __name__ == "__main__":
    main()
