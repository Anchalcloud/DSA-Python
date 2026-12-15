'''## LeetCode 45 – Jump Game II

**Difficulty:** Medium  
**Topics:** Array, Greedy

### Approach: Greedy Algorithm

Solved the problem by tracking the farthest reachable index and the boundary of the current jump range.

- Initialized `jumps` to count the minimum jumps.
- Used `farthest` to track the maximum index reachable so far.
- Used `current_end` to mark the boundary reachable with the current number of jumps.
- Traversed the array up to the second-last index.
- Updated `farthest` using `max(farthest, i + nums[i])`.
- Whenever `i == current_end`, increased the jump count and updated `current_end = farthest`.
- Returned the minimum number of jumps.

### Complexity Analysis

- **Time Complexity:** O(n) – traversed the array once.
- **Space Complexity:** O(1) – used constant extra space.

### Key Learnings

- Understanding greedy range expansion.
- Tracking the farthest reachable position.
- Using a current boundary to determine when another jump is required.
- Finding the minimum jumps without checking every possible path.

**Status:** Greedy implementation completed.'''

#solution
class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        farthest = 0
        current_end = 0
        i = 0
        while i < len(nums)-1:

            farthest = max(farthest, i + nums[i])
            if current_end == i:
                jumps+=1
                current_end = farthest
            i+=1
        return jumps