class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n = len(nums)
        
        @cache
        def solve(idx: int, flag:int):
            if idx >= n:
                return 0
                
            if flag == 0:
                take = nums[idx] + solve(idx+1, 1 - flag)
                skip = solve(idx + 1, flag)
                
                return max(take, skip)
                
            else:
                take = -nums[idx] + solve(idx + 1, 1 - flag)
                skip = solve(idx + 1, flag)
                
                return max(take, skip)
                
                
        ans = solve(0,0)
        return ans