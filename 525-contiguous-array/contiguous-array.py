class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        f ={}
        f[0] = -1
        total = 0
        maxLen = 0

        for i in range(len(nums)):
            total += nums[i] if nums[i] == 1 else -1

            if total in f:
                maxLen = max(maxLen, i - f[total])

            f[total] = f.get(total, i)

        return maxLen