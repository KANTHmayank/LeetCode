class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)

        @lru_cache(None)
        def solve(i, j):
            if i >= m or j >= n:
                return 0

            if text1[i] == text2[j]:
                return 1 + solve(i+1, j+1)

            return max(solve(i, j+1), solve(i+1, j))

        ans = solve(0,0)
        return ans