class Solution:
    def solve(self, id,li,digits,map1,result):
        if id== len(digits) :
            result.append("".join(li))
            return
        s=digits[id]
        for ch in map1[s]:
            li.append(ch)
            self.solve(id+1,li,digits,map1,result)
            li.pop()


    def letterCombinations(self, digits: str) -> list[str]:
        result=[]
        map1={'2':'abc','3':'def','4':'ghi','5':'jkl','6':'mno','7':'pqrs','8':'tuv','9':'wxyz'}
        self.solve(0,[],digits,map1,result)
        return result 