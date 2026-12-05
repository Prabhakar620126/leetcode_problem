class Solution:
    def solve(
        self,
        i: int,
        j1: int,
        j2: int,
        grid: list[list[int]],
        dp: list[list[list[int]]],
    ) -> int:
        n, m = len(grid), len(grid[0])

        # Boundary checks against number of columns (m)
        if j1 < 0 or j1 >= m or j2 < 0 or j2 >= m:
            return float("-inf")

        # Base case: reached the bottom row
        if i == n - 1:
            if j1 == j2:
                return grid[i][j1]
            return grid[i][j1] + grid[i][j2]

        if dp[i][j1][j2] != -1:
            return dp[i][j1][j2]

        maxi = float("-inf")
        curr_cherries = grid[i][j1] if j1 == j2 else grid[i][j1] + grid[i][j2]

        for dj1 in (-1, 0, 1):
            for dj2 in (-1, 0, 1):
                ans = curr_cherries + self.solve(i + 1, j1 + dj1, j2 + dj2, grid, dp)
                maxi = max(maxi, ans)

        dp[i][j1][j2] = maxi
        return dp[i][j1][j2]

    def cherryPickup(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])  # Fixed: m = len(grid[0])
        dp = [[[-1] * m for _ in range(m)] for _ in range(n)]
        return self.solve(0, 0, m - 1, grid, dp)