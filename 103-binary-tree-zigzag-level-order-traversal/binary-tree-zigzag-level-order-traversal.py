# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        
        res = []
        if not root:
            return res

        dq = deque()
        dq.append(root)
        flag = 1
        while dq:
            size = len(dq)
            tmp = [] * size
            
            for i in range(size):
                t = dq.popleft()
                tmp.append(t.val)

                if t.left:
                    dq.append(t.left)

                if t.right:
                    dq.append(t.right)
            if flag == 1:
                res.append(tmp)
            else:
                res.append(tmp[::-1])
            flag = 1 - flag
        return res