class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q=deque()
        row=len(grid)
        col=len(grid[0])
        grid_copy=deepcopy(grid)
        fresh_org=0
        for r in range(row):
            for c in range(col):
                if grid_copy[r][c]==1:
                    fresh_org+=1
                elif grid_copy[r][c]==2:
                    q.append((r,c))
        minute=0
        while q and fresh_org>0:
            minute+=1
            rotten=len(q)
            for _ in range(rotten):
                i,j=q.popleft()
                for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                    new_x=i+dx 
                    new_y=j+dy
                    if new_x<0 or new_x==row or new_y<0 or new_y==col:
                        continue
                    if grid_copy[new_x][new_y]==0 or grid_copy[new_x][new_y]==2:
                        continue
                    fresh_org-=1
                    grid_copy[new_x][new_y]=2
                    q.append((new_x,new_y))
        if fresh_org>0:
            return -1
        return minute

        

        