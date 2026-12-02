class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack=[]
        n=len(nums)
        res=[-1]*len(nums)
        for i in range(2*n-1,-1,-1):
            while len(stack)!=0 and stack[-1]<=nums[i%n]:
                stack.pop()
            

            if i<n and len(stack)!=0 :
                res[i]=stack[-1]
            stack.append(nums[i%n])
        return res


        