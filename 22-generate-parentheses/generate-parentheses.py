class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        # open = 0
        # close = 0
        tmp = []
        res = []

        def checkValid(open:int, close:int):
            if open == n and close == n:
                res.append(''.join(tmp))
                return 

            if open < n:
                tmp.append('(')
                checkValid(open + 1, close)
                tmp.pop()

            if close < open:
                tmp.append(')')
                checkValid(open, close + 1)
                tmp.pop()
            
        checkValid(0, 0)
        return res