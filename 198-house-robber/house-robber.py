class Solution:
    
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        # @cache
        # def loot(idx, n):
        #     if idx >= n:
        #         return 0
        #     looto = nums[idx] + loot(idx + 2, n)
        #     chhodo = loot(idx + 1, n)

        #     return max(looto, chhodo)

        # ans = loot(0, n)
        # return ans

        prev2 = 0
        prev1 = 0

        for i in range(n):
            curr = max(nums[i] + prev2, prev1)
            prev2 = prev1
            prev1 = curr

        return prev1

        