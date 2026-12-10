class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:

        n = len(nums)

        res = [0] * n
        i = 0
        j = n - 1
        k = n - 1
    
        while i <= j:

            if abs(nums[i]) >= abs(nums[j]):
                res[k] = nums[i]*nums[i]
                k -= 1
                i += 1
            else:
                res[k] = nums[j]*nums[j]
                k -= 1
                j -= 1

        return res


        

