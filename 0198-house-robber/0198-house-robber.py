class Solution:
    def rob(self, nums: list[int]) -> int:
        # dp=[-1]*len(nums)
        # return self.solve(nums,len(nums)-1,dp)
        # tabulation with space optimization 
        if not nums:
            return 0
        if len(nums)==1:
            return nums[0]
        prev1=nums[0]
        prev=max(nums[0],nums[1])
        for i in range(2,len(nums)):
            pick=prev1+nums[i]
            not_pick=prev
            curr=max(pick,not_pick)
            prev1=prev
            prev=curr
        return prev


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