'''## LeetCode 1552 – Magnetic Force Between Two Balls

**Difficulty:** Medium  
**Topic:** Binary Search on Answer + Greedy

### Approach
Used Binary Search on Answer to maximize the minimum distance between any two placed balls.

1. Sort the basket positions.
2. Set the search range:
   - `low = 1`
   - `high = position[-1] - position[0]`
3. Calculate `mid` as the candidate minimum distance using an upper midpoint.
4. Use a greedy approach to check whether all `m` balls can be placed:
   - Place the first ball in the first basket.
   - Iterate through the remaining positions.
   - Place another ball whenever the distance from the last placed ball is at least `mid`.
5. If at least `m` balls can be placed, try a larger distance.
6. Otherwise, reduce the search range.
7. Return `low`.

### Python Solution

```python
class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()
        low = 1
        high = position[-1] - position[0]

        while low < high:
            mid = low + (high - low + 1) // 2
            last_position = position[0]
            result = 1

            for i in range(1, len(position)):
                if position[i] - last_position >= mid:
                    result += 1
                    last_position = position[i]

            if result >= m:
                low = mid
            else:
                high = mid - 1

        return low
```

### Complexity Analysis
- **Time Complexity:** `O(n log D)` — sorting takes `O(n log n)` and binary search with greedy checking takes `O(n log D)`, where `D` is the range of basket positions.
- **Space Complexity:** `O(1)` auxiliary space, excluding sorting implementation details.

### Key Learnings
- Binary Search on Answer for maximization problems.
- Greedy placement to check feasibility.
- Why sorting is necessary before greedy placement.
- Using an upper midpoint to avoid infinite loops when finding the maximum feasible value.
- Maintaining the last placed position instead of checking distances from every previous basket.

**Status:** Practiced'''