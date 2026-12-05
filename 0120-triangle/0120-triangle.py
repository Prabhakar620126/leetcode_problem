class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n=len(triangle)
        dp=[[None]*len(row) for row in triangle]
        return self.solve(0,0,triangle,dp)

    def solve(self,i,j,triangle,dp):
        if i==len(triangle)-1:
            return triangle[i][j]
        if dp[i][j] is not None:
            return dp[i][j]

        
        down=self.solve(i+1,j,triangle,dp)
        diag=self.solve(i+1,j+1,triangle,dp)
        dp[i][j]= triangle[i][j]+min(down,diag)
        return dp[i][j]
        