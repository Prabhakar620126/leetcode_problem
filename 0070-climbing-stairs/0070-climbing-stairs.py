class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[-1]*(n+1)
        # return self.solve(n,dp)
        # Tabulation method 
        dp[0]=1
        dp[1]=1
        for i in range(2,n+1):
            dp[i]=dp[i-1]+dp[i-2]
        return dp[n]

    def solve(self,n,dp):
        if n==1 or n==0:
            return 1
        if dp[n]!=-1:
            return dp[n]
        dp[n]= self.solve(n-1,dp) + self.solve(n-2,dp)
        return dp[n]
        