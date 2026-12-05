class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        dp=[[-1]*m for _ in range(n)]
        return self.solve(n-1,m-1,grid,dp)


    def solve(self, i,j,grid,dp):
        if i==0 and j==0:
            return grid[i][j]
        if i<0 or j<0 :
            return float('inf')
        if dp[i][j]!=-1:
            return dp[i][j]
        up=self.solve(i-1,j,grid,dp)
        left=self.solve(i,j-1,grid,dp)
        dp[i][j]= grid[i][j]+min(left,up)
        return dp[i][j]


        