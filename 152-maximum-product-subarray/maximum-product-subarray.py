class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        best = nums[0]
        ans = nums[0]
        max_prod = nums[0]
        min_prod = nums[0]
        for i in range(1, len(nums)):
            a1 = max_prod * nums[i]
            a2 = nums[i]
            a3 = min_prod * nums[i]
            max_prod = max(a1, max(a2, a3))
            min_prod = min(a1, min(a2, a3))

            best = max(a1, max(max_prod, min_prod))
            ans = max(ans, best)

        return ans