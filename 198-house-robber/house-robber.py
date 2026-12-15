class Solution:
    
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        @cache
        def loot(idx, n):
            if idx >= n:
                return 0
            looto = nums[idx] + loot(idx + 2, n)
            chhodo = loot(idx + 1, n)

            return max(looto, chhodo)

        ans = loot(0, n)
        return ans

        