class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        n = len(nums)

        # dp = [[[None]*2 for j in range(2)] for k in range(n)]

        # def solve(i, used, isPlus):
        #     if i == 0:
        #         if not used and isPlus:
        #             dp[i][used][isPlus] = nums[0]
        #             return dp[i][used][isPlus]
        #         else:
        #             dp[i][used][isPlus] =  float('-inf')
        #             return dp[i][used][isPlus]

        #     if dp[i][used][isPlus] is not None:
        #         return dp[i][used][isPlus]

        #     if used and isPlus:
        #         v1 = nums[i] + solve(i-1, True, False)
        #         v2 = solve(i-1, False, True)
        #         dp[i][used][isPlus] = max(v1, v2)
        #         return dp[i][used][isPlus]

        #     if used and not isPlus:
        #         v1 = -nums[i] + solve(i-1, True, True)
        #         v2 = solve(i-1, False, False)
        #         dp[i][used][isPlus] = max(v1, v2)
        #         return dp[i][used][isPlus]

        #     if not used and isPlus:
        #         v1 = nums[i] + solve(i-1, False, False)
        #         v2 = nums[i]
        #         dp[i][used][isPlus] =  max(v1, v2)
        #         return dp[i][used][isPlus]

        #     if not used and not isPlus:
        #         v1 = -nums[i] + solve(i-1, False, True)
        #         dp[i][used][isPlus] =  v1
        #         return dp[i][used][isPlus]
        
        # ans = float('-inf')
        # for i in range(n):
        #     ans = max(ans, solve(i, True,True), solve(i, True,False), solve(i, False, True), solve(i, False, False))

        # return ans


        delPos= float('-inf')
        delNeg = float('-inf')
        noDelPos = nums[0]
        noDelNeg = float('-inf')

        ans = nums[0]

        for i in range(1,n):
            new_delPos = max(nums[i] + delNeg, noDelPos)
            new_delNeg = max(-nums[i] + delPos, noDelNeg)
            new_noDelPos = max(nums[i] + noDelNeg, nums[i])
            new_noDelNeg = -nums[i] + noDelPos

            delPos = new_delPos
            delNeg = new_delNeg
            noDelPos = new_noDelPos
            noDelNeg = new_noDelNeg

            ans = max(ans, delPos, delNeg, noDelPos, noDelNeg)

        return ans

                    