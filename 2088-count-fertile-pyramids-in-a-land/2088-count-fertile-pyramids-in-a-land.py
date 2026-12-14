class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        # Get grid dimensions
        rows, cols = len(grid), len(grid[0])
      
        # dp[i][j] represents the maximum height of pyramid with apex at (i, j)
        dp = [[0] * cols for _ in range(rows)]
        total_pyramids = 0
      
        # Count downward pyramids (apex pointing down)
        # Process from bottom to top since we need values from rows below
        for row in range(rows - 1, -1, -1):
            for col in range(cols):
                if grid[row][col] == 0:
                    # Mark cells with 0 as invalid for pyramid formation
                    dp[row][col] = -1
                elif row == rows - 1 or col == 0 or col == cols - 1:
                    # Boundary cells cannot form pyramids (except size 0)
                    dp[row][col] = 0
                else:
                    # Calculate pyramid height based on three cells below
                    # Take minimum of lower-left, directly below, and lower-right
                    dp[row][col] = min(
                        dp[row + 1][col - 1], 
                        dp[row + 1][col], 
                        dp[row + 1][col + 1]
                    ) + 1
                    # Add number of pyramids with apex at current position
                    total_pyramids += dp[row][col]
      
        # Count upward pyramids (apex pointing up)
        # Process from top to bottom since we need values from rows above
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    # Mark cells with 0 as invalid for pyramid formation
                    dp[row][col] = -1
                elif row == 0 or col == 0 or col == cols - 1:
                    # Boundary cells cannot form pyramids
                    dp[row][col] = 0
                else:
                    # Calculate pyramid height based on three cells above
                    # Take minimum of upper-left, directly above, and upper-right
                    dp[row][col] = min(
                        dp[row - 1][col - 1], 
                        dp[row - 1][col], 
                        dp[row - 1][col + 1]
                    ) + 1
                    # Add number of pyramids with apex at current position
                    total_pyramids += dp[row][col]
      
        return total_pyramids
