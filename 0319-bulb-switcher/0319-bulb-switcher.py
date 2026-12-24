import math

class Solution:
    def bulbSwitch(self, n: int) -> int:
        """
        Calculate the number of bulbs that remain on after n rounds.
      
        Key insight: A bulb ends up ON if it's toggled an odd number of times.
        Bulb i is toggled once for each of its divisors.
        Only perfect squares have an odd number of divisors (because the square root 
        pairs with itself).
      
        Therefore, the answer is the count of perfect squares from 1 to n,
        which equals floor(sqrt(n)).
      
        Args:
            n: Number of bulbs and rounds
          
        Returns:
            Number of bulbs that are on after n rounds
        """
        # The number of perfect squares from 1 to n is floor(sqrt(n))
        return int(math.sqrt(n))
