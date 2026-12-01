class Solution:
    def solve(self,id,row,diag,diag1,board,result,n):
        if id==n:
            result.append(board[:])
            return 
        for i in range(n):
            if row[i]==0 and diag[i+id]==0 and diag1[n-1+id-i]==0:
                board[i]=board[i][:id]+'Q'+board[i][id+1:]
                row[i]=1
                diag[i+id]=1
                diag1[n-1+id-i]=1
                self.solve(id+1,row,diag,diag1,board,result,n)
                board[i]=board[i][:id]+'.'+board[i][id+1:]
                row[i]=0
                diag[i+id]=0
                diag1[n-1+id-i]=0

    def solveNQueens(self, n: int) -> list[list[str]]:
        result=[]
        board=["."*n for _ in range(n)]
        row=[0]*n
        diag=[0]*(2*n-1)
        diag1=[0]*(2*n-1)
        self.solve(0,row,diag,diag1,board,result,n)
        return result

        