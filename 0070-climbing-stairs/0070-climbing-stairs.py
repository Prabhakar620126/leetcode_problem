class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[-1]*(n+1)
        # return self.solve(n,dp)
        # Tabulation method 
        prev1=1
        prev=1
        for curr in range(2,n+1):
            curr=prev1+prev
            prev1=prev
            prev=curr
        return prev

    def solve(self,n,dp):
        if n==1 or n==0:
            return 1
        if dp[n]!=-1:
            return dp[n]
        dp[n]= self.solve(n-1,dp) + self.solve(n-2,dp)
        return dp[n]
        