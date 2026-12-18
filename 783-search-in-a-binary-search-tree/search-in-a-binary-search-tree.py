# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        ans = None

        def solve(node):
            nonlocal ans

            if not node or ans is not None:
                return

            if node.val == val:
                ans = node
                return

            if node.val < val:
                return solve(node.right)
            else:
                return solve(node.left)

        solve(root)
        return ans