# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None
        if root.val==key:
            return self.deletetion(root)
        temp=root 
        while temp:
            if temp.val>key:
                if temp.left and temp.left.val==key:
                    temp.left=self.deletetion(temp.left)
                    break
                temp=temp.left
            else:
                if temp.right and temp.right.val==key:
                    temp.right=self.deletetion(temp.right)
                    break
                temp=temp.right
        return root
    def deletetion(self,root)->[TreeNode]:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        else:
            left_part=root.left
            right_left=self.find(root.right)
            right_left.left=left_part
            return root.right
    def find(self,root)->[TreeNode]:
        while root.left :
            root=root.left
        return root

        

        