# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        # dq = deque()
        # dq.append(root)

        # while dq:
            
        #     t = dq.popleft()

        #     t.left, t.right = t.right, t.left

        #     if t.left:
        #         dq.append(t.left)
        #     if t.right:
        #         dq.append(t.right)

        # return root

        root.left, root.right =root.right, root.left

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root



