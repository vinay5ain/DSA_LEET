class Solution:
    def resultingString(self, s: str) -> str:
        """
        Process a string by removing consecutive characters that are adjacent in the alphabet.
        Two characters are considered adjacent if their ASCII values differ by 1 or 25
        (wrapping around from 'z' to 'a' or 'Z' to 'A').
      
        Args:
            s: Input string to process
          
        Returns:
            The resulting string after all possible removals
        """
        # Use a stack to keep track of characters that haven't been removed
        stack = []
      
        # Process each character in the input string
        for char in s:
            # Check if stack is not empty and current character is adjacent to top of stack
            if stack and abs(ord(char) - ord(stack[-1])) in (1, 25):
                # Remove the top character from stack (forms a pair with current character)
                stack.pop()
            else:
                # Add current character to stack (no adjacent pair found)
                stack.append(char)
      
        # Join all remaining characters in the stack to form the result
        return "".join(stack)
