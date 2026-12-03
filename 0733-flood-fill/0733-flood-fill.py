class Solution:
    def solve(self,i,j,visited,color,i_c,r,c):
        if i<0 or j<0 or i>=r or j>=c:
            return
        if visited[i][j]!=i_c:
            return
        visited[i][j]=color
        for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
            self.solve(i+dx,j+dy,visited,color,i_c,r,c)
        

    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc]==color:
            return image
        visited=deepcopy(image)
        row=len(image)
        col=len(image[0])
        initial_color=image[sr][sc]
        self.solve(sr,sc,visited,color,initial_color,row,col)
        return visited
        