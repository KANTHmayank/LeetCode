class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        res = 0
        visited = [[False]*m for i in range(n)]

        x = [-1,1,0,0]
        y = [0,0,-1,1]

        def valid(i, j):
            if i < 0 or i >= n or j < 0 or j >= m:
                return False
            return True

        def dfs(i,j):
            visited[i][j] = True
            for k in range(4):
                row = i + x[k]
                col = j + y[k]

                if (valid(row,col) and grid[row][col]== '1' and not visited[row][col]):
                    dfs(row,col)
            return


        for i in range(n):
            for j in range(m):
                if (grid[i][j] == '1' and not visited[i][j]):
                    dfs(i, j)
                    res += 1

        return res