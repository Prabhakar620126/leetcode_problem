import heapq
class Solution:
    def countPaths(self, n: int, roads: list[list[int]]) -> int:
        mod=10**9+7
        adj=[[]for _ in range(n)]
        for u,v,t in roads:
            adj[u].append([v,t])
            adj[v].append([u,t])
        
        q=[[0,0]]
        distance=[float('inf')]*n
        distance[0]=0
        way=[0]*n
        way[0]=1
        while q:
            dis,node=heapq.heappop(q)
            if dis>distance[node]:
                continue
            for nxt,d in adj[node]:
                new_dis=dis+d
                if new_dis<distance[nxt]:
                    distance[nxt]=new_dis
                    heapq.heappush(q,[new_dis,nxt])
                    way[nxt]=way[node]
                elif new_dis==distance[nxt]:
                    way[nxt]=(way[node]+way[nxt])%mod
        return way[n-1]%mod


