class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        n, m = len(obstacleGrid), len(obstacleGrid[0])
        dp = {(n - 1, m - 1): 1}

        def dfs(i, j):
            if i == n or j == m or obstacleGrid[i][j]:
                return 0
            if (i, j) in dp:
                return dp[(i, j)]
            dp[(i, j)] = dfs(i + 1, j) + dfs(i, j + 1)
            return dp[(i, j)]
        return dfs(0, 0)