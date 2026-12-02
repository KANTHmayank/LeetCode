class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        temp = []
        self.generate(nums, 0, temp, result)
        return result
    def generate(self, nums:list[int], idx:int, temp: list[int], result:list[int]):
        if idx == len(nums):
            result.append(temp[:])
            return 

        self.generate(nums, idx + 1, temp, result)

        temp.append(nums[idx])
        self.generate(nums, idx + 1, temp, result)
        temp.pop()



