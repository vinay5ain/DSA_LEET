class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Define the four button operations as bit patterns (for up to 6 lights)
        # Each bit represents whether that light gets flipped (1) or not (0)
        button_operations = (
            0b111111,  # Button 1: Flip all lights (lights 1-6)
            0b010101,  # Button 2: Flip even-positioned lights (2, 4, 6)
            0b101010,  # Button 3: Flip odd-positioned lights (1, 3, 5)
            0b100100   # Button 4: Flip lights at positions 3k+1 (1, 4)
        )
      
        # Limit n to 6 since the pattern repeats after 6 lights
        # This optimization works because the button patterns have a cycle of 6
        n = min(n, 6)
      
        # Set to store unique final light states
        unique_states = set()
      
        # Try all possible combinations of button presses (2^4 = 16 combinations)
        for button_combination in range(1 << 4):
            # Count how many buttons are pressed in this combination
            buttons_pressed = button_combination.bit_count()
          
            # Check if this combination is valid:
            # 1. We can't press more buttons than allowed
            # 2. The parity must match (pressing a button twice cancels out)
            if buttons_pressed <= presses and buttons_pressed % 2 == presses % 2:
                # Initialize the final state (all lights initially on)
                final_state = 0
              
                # Apply each selected button operation
                for button_index, operation in enumerate(button_operations):
                    # Check if this button is pressed in the current combination
                    if (button_combination >> button_index) & 1:
                        # XOR applies the flip operation
                        final_state ^= operation
              
                # Mask to keep only the first 6 bits
                final_state &= (1 << 6) - 1
              
                # Shift right to keep only the first n bits
                # This handles cases where n < 6
                final_state >>= (6 - n)
              
                # Add this unique state to our set
                unique_states.add(final_state)
      
        # Return the number of unique states achievable
        return len(unique_states)
