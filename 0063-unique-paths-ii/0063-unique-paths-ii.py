class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        n=len(obstacleGrid)
        m=len(obstacleGrid[0])
        if obstacleGrid[0][0]==1 or obstacleGrid[n-1][m-1]==1:
            return 0
        dp=[[-1]*m for _ in range(n)]
        return self.solve(0,0,obstacleGrid,dp)

    def solve(self,i,j ,mat,dp):
        n=len(mat)
        m=len(mat[0])
        if i==n-1 and j==m-1:
            return 1
        if dp[i][j]!=-1:
            return dp[i][j]
        total=0
        for dx,dy in [[1,0],[0,1]]:
            x=i+dx
            y=j+dy
            if 0<=x<=n-1 and 0<=y<=m-1 and  mat[x][y]==0:
            
                total+=self.solve(x,y,mat,dp)
        dp[i][j]=total
        return dp[i][j]
        
    
        