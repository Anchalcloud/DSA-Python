'''# LeetCode 941 — Valid Mountain Array

**Pattern:** Two Pointers

### Approach
- Start with two pointers: `left = 0` and `right = len(arr) - 1`.
- Move `left` forward while elements are strictly increasing.
- Move `right` backward while elements are strictly decreasing.
- A valid mountain must have a peak that is neither the first nor the last element.
- Both pointers must meet at the same peak.

### Conditions
- The array must contain at least 3 elements.
- There must be a strictly increasing phase followed by a strictly decreasing phase.
- Equal adjacent elements are not allowed.
- The peak cannot be at either boundary.

### Complexity
- **Time:** O(n)
- **Space:** O(1)

### Key Learning
Two pointers can independently identify the increasing and decreasing portions of an array. Their meeting point identifies the mountain peak, provided both phases are valid.'''

#solution

class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        left = 0 
        right = len(arr)-1
        
        while left < right and arr[left] < arr[left + 1]:
            left +=1
            
        if left == 0:
            return False

        if left == right:
            return False

        while left < right and arr[left] > arr[left+1]:
            left+=1

        return left == right
            
            