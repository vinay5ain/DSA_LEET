class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        # Initialize prefix sum and suffix sum
        prefix_sum = 0
        suffix_sum = sum(nums)
      
        # Get the length of the array
        n = len(nums)
      
        # Initialize result index and minimum difference
        result_index = 0
        min_difference = float('inf')
      
        # Iterate through each element in the array
        for i, num in enumerate(nums):
            # Update prefix sum by adding current element
            prefix_sum += num
            # Update suffix sum by removing current element
            suffix_sum -= num
          
            # Calculate average of first (i+1) elements
            left_average = prefix_sum // (i + 1)
          
            # Calculate average of last (n-i-1) elements
            # If no elements remain on the right, set average to 0
            if n - i - 1 == 0:
                right_average = 0
            else:
                right_average = suffix_sum // (n - i - 1)
          
            # Calculate absolute difference between left and right averages
            current_difference = abs(left_average - right_average)
          
            # Update minimum difference and result index if current is smaller
            if current_difference < min_difference:
                result_index = i
                min_difference = current_difference
      
        return result_index
