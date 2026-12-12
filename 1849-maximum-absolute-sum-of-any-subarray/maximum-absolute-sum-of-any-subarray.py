class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        
        ans = abs(nums[0])
        bestSum = nums[0]
        currMax = nums[0]
        currMin = nums[0]

        for i in range(1, len(nums)):
            
            currMax = max(currMax + nums[i], nums[i])
            currMin = min(currMin + nums[i], nums[i])
            bestSum = max(abs(currMax), abs(currMin))  
            # bestSum = a1 if abs(a1) > abs(a2) else a2
            ans = max(ans, bestSum)

        return ans