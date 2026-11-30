import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        # Step 1: Ye alag function hai - check karne wala
        def canEat(k):
            total_hours = 0
            for pile in piles:
                total_hours += math.ceil(pile / k)
            return total_hours <= h

        # Step 2: Ab Binary Search
        low = 1
        high = max(piles)
        ans = high

        while low <= high:
            mid = (low + high) // 2  # ye ek possible k hai

            if canEat(mid) == True:
                ans = mid
                high = mid - 1  # Chota k dhundo
            else:
                low = mid + 1  # Bada k dhundo
        
        return ans

        