# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def solve(root, a, b):
            if root == a or root == b:
                return root
            
            if root.val > b.val > a.val:
                return self.lowestCommonAncestor(root.left, a, b)

            elif root.val < a.val < b.val:
                return self.lowestCommonAncestor(root.right, a, b)

            else:

                ans = root
                return ans

        if p.val > q.val:
            return solve(root, q, p)
        else:
            return solve(root, p, q)