class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m = len(s)
        n = len(t)
        # dp = [[-1]*(n+1) for i in range(m+1)]

        # def solve(i,j):
        #     if j == n:
        #         return 1
        #     if i == m:
        #         return 0
        #     if dp[i][j] != -1:
        #         return dp[i][j]

        #     if s[i] == t[j]:
        #         dp[i][j] =  solve(i+1, j) + solve(i+1, j+1)
        #         return dp[i][j]
        #     else:
        #         dp[i][j] =  solve(i+1, j)
        #         return dp[i][j]

        # ans = solve(0,0)
        # return ans
        

        # dp[0][0] = 1
        # for i in range(1,m+1):
        #     dp[i][0] = 1
        
        # for j in range(1, n+1):
        #     dp[0][j] = 0

        # for i in range(1, m+1):
        #     for j in range(1, n+1):
        #         if s[i-1] == t[j-1]:
        #             dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
        #         else:
        #             dp[i][j] = dp[i-1][j]

        # return dp[m][n]

        prev =[0]*(n+1)
        prev[0] = 1

        for i in range(1,m+1):
            curr = [0]* (n+1)
            curr[0] = 1
            for j in range(1, n+1):
                if s[i-1] == t[j-1]:
                    curr[j] = prev[j-1] + prev[j]
                else:
                    curr[j] = prev[j]

            prev = curr
        return prev[n]