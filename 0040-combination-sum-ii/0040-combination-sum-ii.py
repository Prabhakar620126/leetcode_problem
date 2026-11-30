class Solution:
    def solve(self,id,sum,li,result,candidates,target):
        if sum== target:
            if li not in result:
                result.append(li.copy())
            return
        if sum >target:
            return 
        if id >= len(candidates):
            return
        li.append(candidates[id])
        self.solve(id+1,sum+candidates[id],li,result,candidates,target)
        li.pop()
        while id + 1 < len(candidates) and candidates[id] == candidates[id + 1]:
            id += 1
        self.solve(id+1,sum,li,result,candidates,target)
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result=[]
        self.solve(0,0,[],result,candidates,target)
        return result
