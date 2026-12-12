class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        best1 = nums[0]
        ans1 = nums[0]

        for i in range(1, len(nums)):
            a1 = best1+ nums[i]
            a2 = nums[i]
            best1 = max(a1, a2)
            ans1 = max(best1, ans1)

        best2 = nums[0]
        ans2 = nums[0]

        for i in range(1, len(nums)):
            b1 = best2 + nums[i]
            b2 = nums[i]
            best2 = min(b1, b2)
            ans2 = min(ans2, best2)

        if ans1 < 0:
            return ans1
        ans = max(ans1, sum(nums) - ans2)
        return ans

        