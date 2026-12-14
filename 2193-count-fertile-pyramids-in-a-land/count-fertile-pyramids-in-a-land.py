class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(grid):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            for i in range(m):
                for j in range(n):
                    if grid[i][j] == 1:
                        if i == 0 or j == 0 or j == n - 1:
                            dp[i][j] = 1
                        else:
                            dp[i][j] = 1 + min(
                                dp[i - 1][j - 1],
                                dp[i - 1][j],
                                dp[i - 1][j + 1]
                            )
                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])