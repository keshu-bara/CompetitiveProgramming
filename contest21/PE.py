def solve(n,k,arr):
    notpresent = set()
    present = set(arr)

    for i in range(1,n+1):
        if i not in present:
            notpresent.add(i)
    notpresent= list(notpresent)

    ansarr = []
    l = 0
    for i in range(min(len(notpresent),k)):
        ansarr.append(notpresent[i])
        l += 1
    


    if l == k:
        return ansarr
    
    if l == 0:
        ansarr.append()
        





