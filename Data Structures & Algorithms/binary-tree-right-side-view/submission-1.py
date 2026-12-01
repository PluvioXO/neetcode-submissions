# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # use a stack approach and not a recursive one. 
        if not root: 
            return []
        layers = {} # layer -> list[int]
        stack = [(0, root)] # layer, node
        while len(stack) > 0: 
            layer, node = stack.pop()
            if layer not in layers:
                layers[layer] = [] 
            layers[layer].append(node.val)
            if node.right != None: 
                stack.append((layer+1, node.right))
            if node.left != None:
                stack.append((layer+1, node.left))
        idx = 0 
        ans = [] 
        while idx in layers:
            ans.append(layers[idx][-1])
            idx += 1 
        return ans