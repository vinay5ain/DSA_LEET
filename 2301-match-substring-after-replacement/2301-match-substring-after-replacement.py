from collections import defaultdict
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        """
        Check if substring 'sub' can match any substring in 's' after applying character mappings.
      
        Args:
            s: The main string to search in
            sub: The substring pattern to match
            mappings: List of [old_char, new_char] pairs representing allowed character replacements
      
        Returns:
            True if a match is found, False otherwise
        """
        # Build a dictionary where each character maps to a set of characters it can be replaced with
        replacement_map = defaultdict(set)
        for old_char, new_char in mappings:
            replacement_map[old_char].add(new_char)
      
        # Try to match the substring at each possible starting position in s
        for start_idx in range(len(s) - len(sub) + 1):
            # Extract the candidate substring from s
            candidate = s[start_idx : start_idx + len(sub)]
          
            # Check if every character pair matches (either directly or through mapping)
            is_match = True
            for char_in_s, char_in_sub in zip(candidate, sub):
                # Characters match if they're identical OR if char_in_s can replace char_in_sub
                if not (char_in_s == char_in_sub or char_in_s in replacement_map[char_in_sub]):
                    is_match = False
                    break
          
            if is_match:
                return True
      
        return False
