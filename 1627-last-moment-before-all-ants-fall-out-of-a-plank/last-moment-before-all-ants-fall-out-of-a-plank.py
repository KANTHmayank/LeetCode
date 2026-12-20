class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:
        last = 0
        for i in left:
            last = max(last, i)

        for i in right:
            last = max(last, n - i)

        return last