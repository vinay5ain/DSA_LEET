class Solution:
    def replaceDigits(self, s: str) -> str:
        """
        Replace every digit at odd indices with the character obtained by
        shifting the previous character by the digit's value.
      
        Args:
            s: Input string containing lowercase letters and digits
          
        Returns:
            Modified string with digits replaced by shifted characters
        """
        # Convert string to list for in-place modification
        char_list = list(s)
      
        # Iterate through odd indices (1, 3, 5, ...)
        for i in range(1, len(char_list), 2):
            # Get the previous character (at even index)
            prev_char = char_list[i - 1]
          
            # Get the digit value at current position
            shift_value = int(char_list[i])
          
            # Calculate new character by shifting previous character
            # ord() gets ASCII value, add shift, chr() converts back to character
            new_char = chr(ord(prev_char) + shift_value)
          
            # Replace digit with the new character
            char_list[i] = new_char
      
        # Convert list back to string and return
        return ''.join(char_list)
