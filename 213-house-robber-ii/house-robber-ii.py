class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        @cache
        def pehla(idx, end):
            if idx > end:
                return 0

            return max(nums[idx] + pehla(idx + 2, end), pehla(idx + 1, end))

        # @cache
        # def doosra(idx, end):
        #     if idx > end:
        #         return 0

        #     return max(nums[idx] + doosra(idx + 2, end), doosra(idx + 1, end))

        ek = pehla(0, n-2)
        do = pehla(1, n-1)

        return max(ek, do)
