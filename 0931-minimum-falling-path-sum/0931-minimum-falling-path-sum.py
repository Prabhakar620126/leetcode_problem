class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        mimi=float('inf')
        dp=[[None]*n for _ in range(n)]
        for i in range(n):

            ans=self.solve(0,i,matrix,dp)
            mimi=min(mimi,ans)
        return mimi

    def solve(self,row,col,matrix,dp):
        n=len(matrix)
        if row<0 or row>=n or col<0 or col>=n:
            return float('inf')
        if row==n-1:
            return matrix[row][col]
        if dp[row][col] is not None:
            return dp[row][col]

        l_diag=self.solve(row+1,col-1,matrix,dp)
        down=self.solve(row+1,col,matrix,dp)
        r_diag=self.solve(row+1,col+1,matrix,dp)
        dp[row][col]= matrix[row][col]+min(l_diag,down,r_diag)
        return dp[row][col]
        