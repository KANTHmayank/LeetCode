# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        ans = None
        def solve(node):
            nonlocal ans
            
            if node == None or ans is not None:
                return 0
            left = solve(node.left)
            right = solve(node.right)

            own = 0
            if node == p or node == q:
                own = 1
            total = own + left + right

            if total == 2 and ans == None:
                ans = node

            return total
        
        solve(root)
        return ans