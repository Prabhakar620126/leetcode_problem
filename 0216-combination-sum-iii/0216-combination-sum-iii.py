class Solution:
    def solve(self,id, count, sum,k,n,li,result):
        if count >=k :
            if sum==n:
                result.append(li.copy())
            return 
        if sum >n:
            return 
        if id >9 :
            return 
        li.append(id)
        self.solve(id+1,count+1,sum+id,k,n,li,result)
        li.pop()
        self.solve(id+1,count,sum,k,n,li,result)

    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        result=[]
        self.solve(1,0,0,k,n,[],result)
        return result

        