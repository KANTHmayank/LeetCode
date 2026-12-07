class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]


        # d = {}
        # for i,e in enumerate(nums):
        #     d[e] = i

        # for i in range(len(nums)):
        #     if target - nums[i] in d.keys() and i != d[target - nums[i]]:
        #         return [i, d[target - nums[i]]]

        arr = nums[:]
        arr.sort()
        i = 0
        j = len(arr) - 1
        
        while i < j:
            if arr[i] + arr[j] == target:
                a = arr[i]
                b = arr[j]
                break
            elif arr[i] + arr[j] < target:
                i += 1
            else:
                j -= 1
        res = []
        for i,e in enumerate(nums):
            if e == a or e == b:
                res.append(i)
        return res