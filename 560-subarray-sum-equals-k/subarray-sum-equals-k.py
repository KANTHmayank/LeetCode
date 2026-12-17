class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        f = {}
        f[0] = 1
        res = 0
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            f[total - k] = f.get(total - k, 0) 
            res += f[total - k]

            f[total] = f.get(total,0) + 1

        return res