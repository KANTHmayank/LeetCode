class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        nums.sort()
        n = len(nums)
        for i in range(n-2):
            if (i > 0 and nums[i] == nums[i - 1]):
                continue
            if nums[i] > 0:
                break
            left = i + 1
            right = n - 1

            while(left < right):
                if nums[left] + nums[right] == -nums[i]:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while(left < right and nums[left] == nums[left - 1]):
                        left += 1
                    while(right > left and nums[right] == nums[right + 1]):
                        right -= 1
                
                

                elif nums[left] + nums[right] < -nums[i]:
                    left += 1
                else:
                    right -= 1

        return res
