class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        if grid[0][0]==1:
            return -1
        if grid[row-1][col-1]==1:
            return -1
        distance=[[float('inf')]*col for _ in range(row)]
        q=deque()
        q.append([1,0,0])
        distance[0][0]=1
        while q :
            dis , i ,j=q.popleft()
            if i==row-1 and j==col-1:
                return dis
            for dx , dy in [[-1,0],[-1,-1],[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1]]:
                new_x=i+dx
                new_y=j+dy
                if new_x<0 or new_y<0 or new_x>=row or new_y>=col:
                    continue
                if grid[new_x][new_y]==0:
                    if dis +1 <distance[new_x][new_y]:
                        distance[new_x][new_y]=dis+1
                        q.append([dis+1,new_x,new_y])
        return distance[row-1][col-1] if distance[row-1][col-1]!=float('inf') else -1

        