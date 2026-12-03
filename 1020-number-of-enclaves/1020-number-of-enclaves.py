class Solution:
    def dfs(self,i,j,visited,grid,row,col):
        if i<0 or j<0 or i>=row or j>=col:
            return 
        if visited[i][j]==1:
            return 
        if grid[i][j]==0:
            return 
        visited[i][j]=1
        for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
            self.dfs(i+dx,j+dy,visited,grid,row,col)

    def numEnclaves(self, grid: list[list[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        visited=[[0 for _ in range(col)] for _ in range(row)]
        for i in range(row):
            for j in range(col):
                if i==0 or j==0 or i==row-1 or j==col-1:
                    if grid[i][j]==1  and visited[i][j]==0:
                        self.dfs(i,j,visited,grid,row,col)
        count=0
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1 and visited[i][j]==0:
                    count+=1
        return count

        