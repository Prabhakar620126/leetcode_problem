class Solution:
    def rob(self, nums: list[int]) -> int:
        if nums is None:
            return 0
        if len(nums)==1:
            return nums[0]
        n=len(nums)
        dp=[-1]*(len(nums)-1)
        ans1= self.solve(nums[:-1],n-2,dp)
        dp=[-1]*(len(nums)-1)
        ans2= self.solve(nums[1:],n-2,dp)
        return max(ans1,ans2)
    
    def solve(self,nums,index,dp):
        if index==0:
            return nums[index]
        if index<0:
            return 0
        if dp[index]!=-1:
            return dp[index]
        pick=nums[index]+self.solve(nums,index-2,dp)
        not_pick=self.solve(nums,index-1,dp)
        dp[index]=max(pick,not_pick)
        return dp[index]
        