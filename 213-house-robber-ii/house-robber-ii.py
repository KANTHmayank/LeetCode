class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        # @cache
        # def pehla(idx, end):
        #     if idx > end:
        #         return 0

        #     return max(nums[idx] + pehla(idx + 2, end), pehla(idx + 1, end))

        # @cache
        # def doosra(idx, end):
        #     if idx > end:
        #         return 0

        #     return max(nums[idx] + doosra(idx + 2, end), doosra(idx + 1, end))

        def pehla(idx, end):
            prev2 = 0
            prev1 = 0

            for i in range(idx, end+1):
                curr = max(nums[i] + prev2, prev1)
                prev2 = prev1
                prev1 = curr

            return prev1

        ek = pehla(0, n-2)
        do = pehla(1, n-1)

        return max(ek, do)
