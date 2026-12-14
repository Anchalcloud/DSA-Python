'''## LeetCode 414 – Third Maximum Number

**Difficulty:** Easy  
**Topics:** Array, Sorting

### Approach: Tracking Three Maximum Values

Solved the problem by maintaining the three largest distinct numbers without sorting the entire array.

- Maintained three variables: `first`, `second`, and `third` to track the largest three distinct values.
- Traversed the array once.
- Skipped duplicate values to ensure only distinct numbers were considered.
- Updated the three maximum values whenever a larger number was found.
- Returned the third maximum if it existed; otherwise, returned the maximum number.

### Complexity Analysis

- **Time Complexity:** \(O(n)\) – traversed the array once.
- **Space Complexity:** \(O(1)\) – used only three variables.

### Key Learnings

- Finding distinct maximum values in a single traversal.
- Maintaining multiple maximum values.
- Handling duplicate elements.
- Using constant extra space instead of sorting.

**Status:** Accepted on LeetCode.'''

#solution
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first_max = float('-inf')
        second_max = float('-inf')
        third_max = float('-inf')
  
        i=0
        while i < len(nums):

            if first_max < nums[i]:
                third_max  = second_max
                second_max = first_max
                first_max = nums[i]

            elif nums[i] < first_max and nums[i]  > second_max:
                third_max = second_max
                second_max = nums[i]
            elif nums[i] > third_max and  nums[i] < second_max:
                third_max = nums[i]

            i+=1

        if third_max == float('-inf'):
            return first_max
        else:
            return third_max