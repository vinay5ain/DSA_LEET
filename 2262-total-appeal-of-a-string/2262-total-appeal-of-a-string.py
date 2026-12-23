class Solution:
    def appealSum(self, s: str) -> int:
        # Total sum of appeals across all substrings
        total_appeal_sum = 0
      
        # Current contribution to appeal from substrings ending at current position
        current_contribution = 0
      
        # Track the last seen position of each character (a-z)
        # Initialize with -1 to indicate character hasn't been seen yet
        last_position = [-1] * 26
      
        # Iterate through each character in the string
        for current_index, char in enumerate(s):
            # Convert character to index (0-25 for a-z)
            char_index = ord(char) - ord('a')
          
            # Calculate new substrings that include current character
            # These are all substrings from (last occurrence of char + 1) to current_index
            # Each adds 1 to the appeal count if char wasn't in that substring before
            current_contribution += current_index - last_position[char_index]
          
            # Add current contribution to total
            # This represents appeal sum of all substrings ending at current_index
            total_appeal_sum += current_contribution
          
            # Update last seen position of current character
            last_position[char_index] = current_index
      
        return total_appeal_sum
