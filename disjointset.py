def find(u,v,parent):

    #finding the ultimate parent of u
    pu = parent[u]
    pv = parent[v]

    while pu != u:
        u = pu
        pu = parent[u]

    while pv != v:
        v = pv
        pv = parent[pv]

    if pu == pv:
        return "Same"
    else:
        return "Not Same"




def union_set(arr,n):
    rank = [0]*n
    parent = [i for i in range(n)]
    

    for a in arr:
        u , v = a
        pu ,pv = parent[u] , parent[v]

        while pu != u:
            u = pu
            pu = parent[u]
            

        while pv != v:
            v = pv
            pv = parent[v]

        if rank[pu] == rank[pv]:
            rank[pu] += 1
            parent[pv] = pu

        elif rank[pu] < rank[pv]:
            parent[pu] = parent[pv]

        else:
            parent[pv] = parent[pu]
    return (parent,rank)


parent , rank = union_set([(1,2),(2,3),(4,5),(6,7),(5,6),(3,7)],8)
# print(find(1,7,parent))


class disjointset:

    def __init__(self,v):
        self.rank = [0]*(v+1)
        self.parent = [i for i in range(v+1)]


    def find(self,u,v):
        parent = self.parent
        pu = parent[u]
        pv = parent[v]

        temp_u = u
        while pu != temp_u:
            temp_u = pu
            pu = parent[temp_u]

        parent[u] = pu

        temp_v = v
        while pv != temp_v:
            temp_v = pv
            pv = parent[temp_v]

        parent[v] = pv

        if pu == pv:
            return True
        else:
            return False
        
    def union(self,u,v):
        parent = self.parent
        rank = self.rank


        pu = parent[u]
        pv = parent[v]

        temp_u = u
        while pu != temp_u:
            temp_u = pu
            pu = parent[temp_u]

        parent[u] = pu

        temp_v = v
        while pv != temp_v:
            temp_v = pv
            pv = parent[temp_v]

        parent[v] = pv

        if rank[pu] > rank[pv]:
            parent[v] = parent[u]

        else:
            parent[u] = parent[v]


dis_set = disjointset(7)

adj = [(1,2),(2,3),(4,5),(6,7),(5,6)]

for a in adj:
    u , v = a
    dis_set.union(u,v)
print(dis_set.find(3,7))
    


    

