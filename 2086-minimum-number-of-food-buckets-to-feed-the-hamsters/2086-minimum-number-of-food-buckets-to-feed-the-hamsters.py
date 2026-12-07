class Solution:
    def minimumBuckets(self, street: str) -> int:
        """
        Find the minimum number of buckets needed to feed all houses.
        Each bucket can feed adjacent houses (left and/or right).
      
        Args:
            street: String where 'H' represents a house and '.' represents an empty spot
      
        Returns:
            Minimum number of buckets needed, or -1 if impossible
        """
        bucket_count = 0
        index = 0
        street_length = len(street)
      
        # Iterate through each position in the street
        while index < street_length:
            if street[index] == 'H':
                # Check if we can place a bucket on the right (preferred)
                # This allows the bucket to potentially feed multiple houses
                if index + 1 < street_length and street[index + 1] == '.':
                    # Place bucket on the right, skip the next position
                    # since the bucket feeds the current house
                    index += 2
                    bucket_count += 1
                # Check if we can place a bucket on the left
                elif index > 0 and street[index - 1] == '.':
                    # Place bucket on the left (it feeds current house)
                    bucket_count += 1
                else:
                    # No valid position for a bucket to feed this house
                    return -1
          
            # Move to the next position
            index += 1
      
        return bucket_count
