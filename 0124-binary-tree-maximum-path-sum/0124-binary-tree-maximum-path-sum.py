# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,root):
        if root==None :
            return 0
        
        left_sum=max(0,self.solve(root.left))
        right_sum=max(0,self.solve(root.right))
        self.total= max(self.total , left_sum + root.val + right_sum)
        return root.val+max(left_sum,right_sum)
        

    def maxPathSum(self, root: TreeNode | None) -> int:
        self.total=float("-inf")
        self.solve(root)
        
        return self.total
        