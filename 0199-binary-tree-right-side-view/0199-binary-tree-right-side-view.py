# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self, root,level,ans):
        if root is None:
            return
        if len(ans)==level:
            ans.append(root.val)
        self.solve(root.right,level+1,ans)
        self.solve(root.left,level+1,ans)
         
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        ans=[]
        self.solve(root,0,ans)
        return ans
        