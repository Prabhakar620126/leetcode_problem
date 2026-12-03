from collections import deque
class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        row=len(mat)
        col=len(mat[0])
        q=deque()
        visited=[[0 for _ in range(col) ] for _ in range(row)]
        distance=[[0 for _ in range(col) ] for _ in range(row)]
        for i in range(row):
            for j in range(col):
                if mat[i][j]==0:
                    q.append([i,j,0])
                    visited[i][j]=1
        while q :
            i,j,dis=q.popleft()
            distance[i][j]=dis
            for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
                new_x=i+dx
                new_y=j+dy
                if new_x<0 or new_x>=row or new_y<0 or new_y>=col:
                    continue
                if visited[new_x][new_y]==1:
                    continue
                q.append([new_x,new_y,dis+1])
                visited[new_x][new_y]=1 
        return distance


