# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        res = deque()
        if not root:
            return list(res)

        dq = deque()
        dq.append(root)

        while dq:
            size = len(dq)
            tmp = []*size

            for i in range(size):
                t= dq.popleft()
                tmp.append(t.val)

                if t.left:
                    dq.append(t.left)
                if t.right:
                    dq.append(t.right)

            res.appendleft(tmp)
        return list(res)