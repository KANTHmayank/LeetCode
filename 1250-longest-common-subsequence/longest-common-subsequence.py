class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)

        if n > m:
            text1, text2 = text2, text1
            m,n = n,m

        # dp = [[0]*(n+1) for i in range(m+1)]

        # prev = [0]* (n+1)
        curr = [0] * (n+1)
        
        for i in range(1,m+1):
            prev_diag = 0
            for j in range(1, n+1):
                temp = curr[j]
                if text1[i-1] == text2[j-1]:
                    curr[j] = 1 + prev_diag

                else:
                    curr[j] = max(curr[j], curr[j-1])

                prev_diag = temp
            # prev = curr
        return curr[n]


        # @lru_cache(None)
        # def solve(i, j):
        #     if i >= m or j >= n:
        #         return 0

        #     if text1[i] == text2[j]:
        #         return 1 + solve(i+1, j+1)

        #     return max(solve(i, j+1), solve(i+1, j))

        # ans = solve(0,0)
        # return ans

        