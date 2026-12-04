class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        open = 0
        close = 0
        tmp = []
        res = []

        def checkValid(open, close, tmp, res):
            if open == n and close == n:
                res.append(''.join(map(str,tmp)))
                return res

            if open < n:
                tmp.append('(')
                checkValid(open + 1, close, tmp, res)
                tmp.pop()

            if close < open:
                tmp.append(')')
                checkValid(open, close + 1, tmp, res)
                tmp.pop()
            return res
        return checkValid(0, 0, tmp, res)