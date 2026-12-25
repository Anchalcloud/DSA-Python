'''# LeetCode 658 – Find K Closest Elements

**Difficulty:** Medium  
**Topic:** Binary Search, Sliding Window, Arrays

### Approach: Binary Search on Window Position

- Instead of searching for individual elements, use binary search to find the starting index of a window of size `k`.
- Initialize the search range from `0` to `len(arr) - k`.
- Compare the distance between `x` and the leftmost element with the distance between the first element outside the window and `x`.
- If the left side is closer or equally close, search the left half.
- Otherwise, move to the right half.
- Return the `k` elements starting from the final window position.

### Complexity Analysis

- **Time Complexity:** O(log(n-k) + k) — binary search plus returning the window.
- **Space Complexity:** O(1) auxiliary space, excluding the returned list.

### Key Learnings

- Binary search can be applied to a window's starting position, not just an individual element.
- Choosing the correct midpoint and updating search boundaries prevents infinite loops and index errors.
- Python slicing uses an exclusive ending index: `arr[st:st+k]`.
- When distances are equal, choosing the left window preserves the smaller elements.

**Status:** Implementation completed; submission result not yet confirmed.'''

#solution
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        st = 0
        end = len(arr) - k

        while st < end:
            mid = st + (end - st) // 2

            left_distance = x - arr[mid]
            right_distance = arr[mid + k] - x

            if left_distance <= right_distance:
                end = mid
            else:
                st = mid + 1

        return arr[st:st+k]
    