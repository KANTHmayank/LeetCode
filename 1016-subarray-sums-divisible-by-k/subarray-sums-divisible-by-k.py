class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        f = {}
        f[0]=1

        res = 0
        total = 0

        for i in range(len(nums)):
            total += nums[i]

            res += f.get(total % k,0)

            f[total % k] = f.get(total % k,0) + 1

        return res


