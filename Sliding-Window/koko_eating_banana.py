'''# LeetCode 875 — Koko Eating Bananas

**Difficulty:** Medium  
**Pattern:** Binary Search on Answer

### Problem
Find the minimum eating speed `k` at which Koko can finish all banana piles within `h` hours.

### Approach
1. Set the binary search boundaries:
   - `low = 1`
   - `high = max(piles)`
2. Calculate the middle eating speed.
3. Calculate the total hours required using ceiling division:

   `hours += (pile + mid - 1) // mid`

4. Check the feasibility:
   - If `hours <= h`, the speed is valid. Search for a smaller speed using `high = mid - 1`.
   - If `hours > h`, the speed is too slow. Increase it using `low = mid + 1`.
5. Return `low`.

### Complexity
- **Time:** `O(n × log(max(piles)))`
- **Space:** `O(1)`

### Key Learnings
- Binary Search on Answer.
- Finding the minimum feasible value.
- Ceiling division without using floating-point arithmetic.
- Monotonic feasibility checking.

### Takeaway
Binary search can efficiently find the minimum value that satisfies a given time constraint.'''

#Solution
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1 
        high = max(piles)
        while low < high:
            mid = low + (high - low)//2
            hours=0
            for  pile in piles:
                hours += (pile + mid - 1) // mid

            if hours <= h :
                high = mid
            else:
                low = mid + 1

        return high
            