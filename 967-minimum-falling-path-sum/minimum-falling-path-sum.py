class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])

        @cache
        def solve(i, j):
            if j < 0 or j >= n:
                return float('inf')

            if i == m-1:
                return matrix[i][j]

            path1 = matrix[i][j] + solve(i + 1, j - 1)
            path2 = matrix[i][j] + solve(i + 1, j)
            path3 = matrix[i][j] + solve(i + 1, j + 1)

            return min(path1, min(path2, path3))

        minSum = float('inf')
        for x in range(n):
            minSum = min(minSum, solve(0, x))

        return minSum