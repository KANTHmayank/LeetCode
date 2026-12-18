# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        root1 = root
        root2 =root

        def solve(a, b):
            if a == None and b == None:
                return True
            if a == None or b == None:
                return False
            if a.val != b.val:
                return False

            a1 = solve(a.left, b.right)
            a2 = solve(a.right, b.left)

            return a1 and a2

        ans = solve(root1, root2)
        return ans