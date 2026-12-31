class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)
        dp = [[-1]* (n+1) for i in range(m+1)]
        def solve(i,j):
            if j == 0:
                dp[i][j] = (i == 0)
                return dp[i][j]
            if dp[i][j] != -1:
                return dp[i][j]

            if i > 0 and j > 0 and (p[j-1] == '.' or p[j-1] == s[i-1]):
                dp[i][j] = solve(i-1, j-1)
                return dp[i][j]

            if p[j-1] == '*':
                take = False
                if i > 0 and j > 0 and (p[j-2] == '.' or p[j-2] == s[i-1]):
                    take = solve(i-1, j) # Match hoga toh kitni bhi baar ho sakta hai

                notTake = solve(i, j-2) # nahi match karwa rahe toh skip kardo 

                dp[i][j] =  take or notTake
                return dp[i][j]
            dp[i][j] = False
            return dp[i][j]

        return solve(m,n)

