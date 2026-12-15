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

        # def pehla(idx, end):
        #     prev2 = 0
        #     prev1 = 0

        #     for i in range(idx, end+1):
        #         curr = max(nums[i] + prev2, prev1)
        #         prev2 = prev1
        #         prev1 = curr

        #     return prev1

        # ek = pehla(0, n-2)
        # do = pehla(1, n-1)

        # return max(ek, do)


        memo = {}

        def solve(idx:int, pehlaLoota:bool):
            if idx >= n:
                return 0

            if (idx, pehlaLoota) in memo:
                return memo[(idx, pehlaLoota)]

            if idx == n-1 and pehlaLoota:
                return 0

            looto = nums[idx] + solve(idx + 2, pehlaLoota or idx == 0)
            chhoro = solve(idx + 1, pehlaLoota)

            memo[(idx, pehlaLoota)] =  max(looto, chhoro)
            return memo[(idx, pehlaLoota)]
            
        ans = solve(0, False)
        return ans