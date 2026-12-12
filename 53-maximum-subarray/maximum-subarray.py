class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # sumSub = float('-inf')
        # ans = float('-inf')

        n = len(nums)
        # ans = float('-inf')
        # for i in range(n):
        #     sumSub = 0
        #     for j in range(i, n):
        #         sumSub += nums[j]
        #         ans = max(ans, sumSub)
        # return ans


        best = nums[0]
        ans = nums[0]

        for i in range(1,n):
            a1 = best + nums[i]
            a2= nums[i]
            best= max(a1,a2)
            ans = max(ans, best)

        return ans

