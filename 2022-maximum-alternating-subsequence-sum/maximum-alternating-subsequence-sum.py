class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n = len(nums)
        
        # @cache
        # def solve(idx: int, flag:int):
        #     if idx >= n:
        #         return 0
                
        #     if flag == 0:
        #         take = nums[idx] + solve(idx+1, 1 - flag)
        #         skip = solve(idx + 1, flag)
                
        #         return max(take, skip)
                
        #     else:
        #         take = -nums[idx] + solve(idx + 1, 1 - flag)
        #         skip = solve(idx + 1, flag)
                
        #         return max(take, skip)
                


                
        # ans = solve(0,0)
        # return ans


        dp = [[0]* 2 for i in range(n)]

        dp[0][0] = 0
        dp[0][1] = nums[0]

        for i in range(1,n):
            dp[i][0] = max(dp[i - 1][1] - nums[i], dp[i - 1][0])

            dp[i][1] = max(dp[i - 1][0] + nums[i], dp[i - 1][1])

        return max(dp[n - 1][0], dp[n - 1][1])

        