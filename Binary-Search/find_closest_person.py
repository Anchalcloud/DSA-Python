'''# LeetCode 3516 – Find Closest Person

**Difficulty:** Easy  
**Topics:** Math, Conditional Statements

### Approach: Absolute Distance Comparison

- Calculate the distance between person 1 and person 3 using `abs(z - x)`.
- Calculate the distance between person 2 and person 3 using `abs(z - y)`.
- Compare both distances.
- Return `1` if person 1 is closer, `2` if person 2 is closer, or `0` if both are equally far away.

### Complexity Analysis

- **Time Complexity:** O(1) – Only a fixed number of arithmetic and comparison operations.
- **Space Complexity:** O(1) – No additional data structures are used.

### Key Learnings

- Practiced absolute difference using Python's `abs()`.
- Learned to handle negative differences correctly.
- Used conditional statements to compare distances.
- Recognized that a simple mathematical solution can be optimal.

**Status:** Implementation completed.'''
#solution
class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:

        if abs(z - x) == abs(z - y):
            return 0
        elif abs(z - x) < abs(z - y):
            return 1
        else:
            return 2