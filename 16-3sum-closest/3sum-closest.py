class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        bestSum = float('inf')
        nums.sort()
        n =len(nums)

        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left = i + 1
            right = n - 1

            while left < right:
                threeSum = nums[i] + nums[left] + nums[right]
                if abs(target - threeSum) < abs(target - bestSum):
                    bestSum = threeSum
                if threeSum < target:
                    left += 1
                elif threeSum > target:
                    right -= 1
                else:
                    return threeSum
        return bestSum