from typing import List
from collections import Counter

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        # Count the frequency of each string in the array
        frequency_map = Counter(arr)
      
        # Iterate through the array in original order
        for string in arr:
            # Check if the current string appears exactly once (is distinct)
            if frequency_map[string] == 1:
                # Decrement k for each distinct string found
                k -= 1
                # If we've found the k-th distinct string, return it
                if k == 0:
                    return string
      
        # If there are fewer than k distinct strings, return empty string
        return ""
