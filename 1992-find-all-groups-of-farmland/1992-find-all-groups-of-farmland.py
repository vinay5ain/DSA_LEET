class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        """
        Find all rectangular farmlands in the grid.
        Each farmland is represented as [top_left_row, top_left_col, bottom_right_row, bottom_right_col].
      
        Args:
            land: 2D grid where 1 represents farmland and 0 represents forested land
      
        Returns:
            List of coordinates representing each rectangular farmland
        """
        rows, cols = len(land), len(land[0])
        result = []
      
        # Iterate through each cell in the grid
        for row in range(rows):
            for col in range(cols):
                # Skip if current cell is not farmland (0)
                if land[row][col] == 0:
                    continue
              
                # Skip if current cell is not the top-left corner of a farmland
                # (has farmland to the left or above)
                if (col > 0 and land[row][col - 1] == 1) or \
                   (row > 0 and land[row - 1][col] == 1):
                    continue
              
                # Found top-left corner of a farmland, now find bottom-right corner
                bottom_row, right_col = row, col
              
                # Extend downward to find the bottom boundary
                while bottom_row + 1 < rows and land[bottom_row + 1][col] == 1:
                    bottom_row += 1
              
                # Extend rightward to find the right boundary
                while right_col + 1 < cols and land[bottom_row][right_col + 1] == 1:
                    right_col += 1
              
                # Add the farmland coordinates to result
                result.append([row, col, bottom_row, right_col])
      
        return result
