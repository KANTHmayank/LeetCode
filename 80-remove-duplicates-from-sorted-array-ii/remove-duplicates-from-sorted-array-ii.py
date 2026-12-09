class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # lauda = 0
        # muqaam = 1

        # bajji = 1
        # # orgasm = 
        # while muqaam < len(nums):
        #     if nums[muqaam] == nums[muqaam - 1]:
        #         if(bajji < 2):
        #             lauda += 1
        #             # nums[lauda] = nums[muqaam]
                    
        #             bajji += 1
        #         muqaam += 1

        #     else:
        #         nums[lauda + 1] = nums[muqaam]
        #         bajji = 1
        #         # orgasm += 1
        #         lauda += 1
        #         muqaam += 1
        # return lauda + 1


        k = 0
        for x in nums:
            if k < 2 or x != nums[k - 2]:
                nums[k] = x
                k += 1

        return k
