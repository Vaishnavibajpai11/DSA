
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(grid):
            m = len(grid)
            n = len(grid[0])

            dp = [[0] * n for _ in range(m)]
            total = 0

            for r in range(m - 1, -1, -1):
                for c in range(n):
                    if grid[r][c] == 0:
                        continue

                    dp[r][c] = 1

                    if 0 < c < n - 1 and r + 1 < m:
                        dp[r][c] += min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )

                    total += dp[r][c] - 1

            return total

        pyramids = count(grid)

        # Reverse rows to count inverse pyramids
        inverse_grid = grid[::-1]
        inverse_pyramids = count(inverse_grid)

        return pyramids + inverse_pyramids
