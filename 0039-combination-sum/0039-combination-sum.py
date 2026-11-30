class Solution:
    def solve(self,id,sum,li,result,candidates,target):
        if sum== target:
            result.append(li.copy())
            return
        if sum >target:
            return 
        if id >= len(candidates):
            return
        li.append(candidates[id])
        self.solve(id,sum+candidates[id],li,result,candidates,target)
        li.pop()
        
        self.solve(id+1,sum,li,result,candidates,target)

        

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result=[]
        li=[]
        self.solve(0,0,li,result,candidates,target)
        return result
        