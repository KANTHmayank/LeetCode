class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        f = {}
        f[0] = -1

        total = 0

        for i in range(len(nums)):
            total += nums[i]

            if total % k in f.keys():
                if i - f.get(total % k,i) >= 2:
                    return True

            f[total % k] = f.get(total % k, i) 

        return False
