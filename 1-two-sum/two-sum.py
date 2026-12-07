class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]


        d = {}
        for i,e in enumerate(nums):
            d[e] = i

        for i in range(len(nums)):
            if target - nums[i] in d.keys() and i != d[target - nums[i]]:
                return [i, d[target - nums[i]]]