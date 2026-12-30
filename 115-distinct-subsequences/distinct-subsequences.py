class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m = len(s)
        n = len(t)
        dp = [[-1]*n for i in range(m)]

        def solve(i,j):
            if j == n:
                return 1
            if i == m:
                return 0
            if dp[i][j] != -1:
                return dp[i][j]

            if s[i] == t[j]:
                dp[i][j] =  solve(i+1, j) + solve(i+1, j+1)
                return dp[i][j]
            else:
                dp[i][j] =  solve(i+1, j)
                return dp[i][j]

        ans = solve(0,0)
        return ans
        
