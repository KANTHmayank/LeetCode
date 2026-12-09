class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i= 0
        j = 0
        while j < len(nums):
            if nums[i] == nums[j]:
                j += 1
            else:
                nums[i+1],nums[j] = nums[j], nums[i+1]
                i += 1
                j += 1
        return len(nums[:i+1])