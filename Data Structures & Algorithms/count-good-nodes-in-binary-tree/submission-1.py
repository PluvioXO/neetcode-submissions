# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # a node is a good node if the nodes above it (in the path to that node) are all leq than it. 
        stack = [(-10**9, root)] # [(highest seen so far, current node)]
        ans = 0 
        while len(stack) > 0: 
            highest, current = stack.pop()
            if current.val >= highest: 
                ans += 1
            highest = max(highest, current.val)
            if current.left != None:
                stack.append((highest, current.left))
            if current.right != None: 
                stack.append((highest, current.right))
        return ans; 