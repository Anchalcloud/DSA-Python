'''# LeetCode 162 — Find Peak Element

**Difficulty:** Medium  
**Pattern:** Binary Search

### Problem
Find a peak element in an array where a peak is an element strictly greater than its neighbours.

The solution must run in `O(log n)` time.

### Approach
1. Initialize `low = 0` and `high = len(nums) - 1`.
2. Use binary search while `low < high`.
3. Calculate the middle index:
   `mid = low + (high - low) // 2`
4. Compare `nums[mid]` with `nums[mid + 1]`:
   - If `nums[mid] < nums[mid + 1]`, the array is increasing towards the right. Move right: `low = mid + 1`.
   - Otherwise, a peak exists at `mid` or somewhere to its left. Move left: `high = mid`.
5. Return `low`.

### Complexity
- **Time:** `O(log n)`
- **Space:** `O(1)`

### Key Learnings
- Binary search on an unsorted array.
- Understanding the increasing and decreasing slope.
- Eliminating half of the search space using neighbouring comparisons.
- Finding a peak without checking every element.

### Takeaway
Binary search is not limited to sorted arrays. We can also use it when a property such as the slope helps us identify which direction contains a valid answer.'''

#Solution
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        low = 0
        high = len(nums) - 1
        while low < high:
            mid = low + (high - low) // 2

            if nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid

        return high