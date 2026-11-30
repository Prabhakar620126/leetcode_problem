class Solution:
    def solve(self,id,total,li,result):
        if total<0 or total>len(li)//2 :
            return
        if id==len(li) :
            if total==0:
                result.append("".join(li))
            return
        
        li[id]='('
        self.solve(id+1,total+1,li,result)
        li[id]=')'
        self.solve(id+1,total-1,li,result)


    def generateParenthesis(self, n: int) -> list[str]:
        result=[]
        li=['']*(2*n)
        self.solve(0,0,li,result)
        return result
        