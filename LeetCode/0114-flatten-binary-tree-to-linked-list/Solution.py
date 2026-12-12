# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        
        if not root:
            return

        #找到左边最右侧的
        cur=root
        while cur:
            if cur.left:
                prev=cur.left
                while prev.right:
                    prev=prev.right
    
                #把右边移动到左边
                prev.right=cur.right
                #左边移动到右边
                cur.right=cur.left
                cur.left=None
            cur=cur.right
      
    