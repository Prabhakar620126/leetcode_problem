class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        adj=[[] for _ in range(n)]
        for u,v,c in flights:
            adj[u].append([v,c])
        distance=[float('inf')]*n
        distance[src]=0
        q=deque()
        q.append([0,src,0])
        while q:
            step , node, cost=q.popleft()
            if step>k:
                continue
            for n , wt in adj[node]:
                new_cost=cost+wt 
                if distance[n]>new_cost:
                    distance[n]=new_cost
                    q.append([step+1,n,new_cost])
        return distance[dst] if distance[dst]!=float('inf') else -1






        