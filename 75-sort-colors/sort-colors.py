class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeroCount = 0
        oneCount = 0
        twoCount = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                zeroCount += 1
            elif nums[i] == 1:
                oneCount += 1
            else:
                twoCount += 1

        for i in range(zeroCount):
            nums[i] = 0
        for i in range(zeroCount, zeroCount + oneCount):
            nums[i] = 1
        for i in range(zeroCount + oneCount, zeroCount + oneCount + twoCount):
            nums[i] = 2
