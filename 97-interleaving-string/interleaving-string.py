class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        dp = [[-1]* (len(s2)+1) for i in range(len(s1)+1)]

        if len(s1) + len(s2) != len(s3):
                return False

        def solve(i,j):
            
            if i + j  == len(s3):
                dp[i][j] =  True
                return dp[i][j]

            if dp[i][j] != -1:
                return dp[i][j]

            if i < len(s1) and s1[i] == s3[i+j] and j < len(s2) and s2[j] == s3[i+j]:
                dp[i][j] = solve(i+1, j) or solve(i, j+1)
                return dp[i][j]

            if i < len(s1) and s1[i] == s3[i+j]:
                dp[i][j] = solve(i+1, j)
                return dp[i][j]

            if j < len(s2) and s2[j] == s3[i+j]:
                dp[i][j] = solve(i, j+1)
                return dp[i][j]
                
            dp[i][j] = False
            return dp[i][j]

        return solve(0,0)