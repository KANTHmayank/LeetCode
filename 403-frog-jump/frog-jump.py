class Solution:
    def canCross(self, stones: list[int]) -> bool:
        stone_set = set(stones)

        res1 = res2 = res3 = False

        @cache
        def solve(curr, k):
            res1 = res2 = res3 = False

            if curr == stones[-1]:
                return True

            if k-1 > 0 and curr + k - 1 in stone_set:
                res1 = solve(curr + k - 1, k - 1)
            if k > 0 and curr + k in stone_set:
                res2 = solve(curr + k, k)
            if curr + k + 1 in stone_set:
                res3 = solve(curr + k + 1, k + 1)

            return res1 or res2 or res3
        
        ans = solve(0,0)
        return ans
            