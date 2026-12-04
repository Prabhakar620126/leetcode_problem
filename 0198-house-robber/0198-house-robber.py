class Solution:
    def rob(self, nums: list[int]) -> int:
        dp=[-1]*len(nums)
        return self.solve(nums,len(nums)-1,dp)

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