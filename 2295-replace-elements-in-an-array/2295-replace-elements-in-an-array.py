class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # Create a dictionary mapping each value to its index in nums
        # This allows O(1) lookup of where each value is located
        value_to_index = {value: index for index, value in enumerate(nums)}
      
        # Process each operation [old_value, new_value]
        for old_value, new_value in operations:
            # Get the index where old_value is currently located
            index = value_to_index[old_value]
          
            # Replace old_value with new_value at that index
            nums[index] = new_value
          
            # Update the dictionary: new_value now occupies the index
            value_to_index[new_value] = index
          
            # Note: We don't need to delete old_value from the dictionary
            # since it won't be referenced again (problem guarantees uniqueness)
      
        return nums
