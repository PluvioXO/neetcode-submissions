# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        ans = True 
        def search(current): 
            nonlocal ans; 
            if current == None: 
                return 0
            left = 1 + search(current.left)
            right = 1 + search(current.right)

            if abs(left-right) > 1: 
                ans = False 
            return max(left, right)
        search(root)
        return ans; 

        