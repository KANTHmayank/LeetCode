class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)

        @cache
        def solve(i,j):
            if i >= m and j >= n:
                return 0
            if i >= m:
                return n - j 
            if j >= n:
                return m - i 

            if word1[i] == word2[j]:
                return solve(i+1, j+1)

            insert = 1 + solve(i, j+1)
            delete = 1 + solve(i+1, j)
            replace = 1 + solve(i+1, j+1)

            return min(insert, min(delete, replace))

        ans = solve(0,0)
        return ans