'''# LeetCode 153 — Find Minimum in Rotated Sorted Array

**Difficulty:** Medium  
**Pattern:** Binary Search

### Problem
Find the minimum element in a rotated sorted array with unique elements in `O(log n)` time.

### Approach
1. Initialize `low = 0` and `high = len(nums) - 1`.
2. Run binary search while `low < high`.
3. Calculate `mid = low + (high - low) // 2`.
4. Compare `nums[mid]` with `nums[high]`:
   - If `nums[mid] > nums[high]`, the minimum is in the right half. Set `low = mid + 1`.
   - Otherwise, the minimum is at `mid` or in the left half. Set `high = mid`.
5. Return `nums[low]`.

### Complexity
- **Time:** `O(log n)`
- **Space:** `O(1)`

### Key Learnings
- Binary search on rotated sorted arrays.
- Using comparisons to identify the sorted portion.
- Eliminating half of the search space.
- Understanding why `high = mid` instead of `mid - 1` is necessary.

### Takeaway
By comparing the middle element with the rightmost element, we can identify which half contains the minimum without checking every element.'''

#SOLUTION
class Solution:
    def findMin(self, nums: list[int]) -> int:
        low = 0
        high = len(nums)-1
        while low < high:
            mid = low + (high - low)//2

            if nums[mid] > nums[high]:
                low = mid+1
            else:
                high = mid

        return nums[high]