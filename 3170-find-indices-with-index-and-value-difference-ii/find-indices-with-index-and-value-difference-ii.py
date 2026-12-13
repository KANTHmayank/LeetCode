class Solution:
    def findIndices(self, nums: List[int], indexDifference: int, valueDifference: int) -> List[int]:
        f = {}
        ans = [-1, -1]
        maxIdx =0
        minIdx = 0

        if indexDifference >= len(nums):
            return ans
        for i in range(indexDifference, len(nums)):
            if nums[i - indexDifference] < nums[minIdx]:
                minIdx = i - indexDifference
            if nums[i - indexDifference] > nums[maxIdx]:
                maxIdx = i - indexDifference
            
            if abs(nums[i] - nums[minIdx]) >= valueDifference:
                ans = [minIdx, i]

            if abs(nums[i] - nums[maxIdx]) >= valueDifference:
                ans = [maxIdx, i]

        return ans


