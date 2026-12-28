'''# LeetCode 665 – Non-decreasing Array

**Difficulty:** Medium  
**Topics:** Array, Greedy

## Problem
Determine whether an array can be made non-decreasing by modifying at most one element.

A non-decreasing array satisfies:

`nums[i] <= nums[i + 1]`

## Approach: Greedy

1. Traverse the array and identify adjacent elements where `nums[i] > nums[i+1]`.
2. Count the number of violations.
3. If more than one violation occurs, return `False`.
4. When a violation is found:
   - If `i == 0` or `nums[i-1] <= nums[i+1]`, modify the current element: `nums[i] = nums[i+1]`.
   - Otherwise, modify the next element: `nums[i+1] = nums[i]`.
5. If the traversal finishes with at most one modification, return `True`.

## Complexity Analysis

- **Time Complexity:** O(n) – Traverse the array once.
- **Space Complexity:** O(1) – Only constant extra variables are used.

## Key Learnings

- Understanding non-decreasing versus strictly increasing arrays.
- Applying greedy decisions based on neighbouring elements.
- Handling boundary conditions to avoid index errors.
- Modifying elements strategically to maintain array order.
- Counting violations to enforce the one-modification constraint.

## Status
Greedy implementation completed.  
'''

#solution
class Solution:
    def checkPossibility(self, nums: list[int]) -> bool:
        i=0
        changes=0
        while  i < len(nums)-1:
            if nums[i] > nums[i+1]:
                changes+=1

                if  changes >1:
                    return False
                
                if i == 0 or nums[i-1] <= nums[i+1]:
                    nums[i] = nums[i+1]
                else:
                    nums[i+1] = nums[i]

            i+=1
        return True