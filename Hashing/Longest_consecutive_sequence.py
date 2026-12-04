'''# LeetCode 128 — Longest Consecutive Sequence

**Difficulty:** Medium  
**Topics:** Array, Hash Set  
**Pattern:** Hash Set + Sequence Expansion

### Approach
1. Convert the array into a set for efficient average O(1) membership checks.
2. Iterate through each unique number.
3. Identify a starting point when `num - 1` does not exist in the set.
4. Expand the sequence using a while loop, checking whether `value + 1` exists.
5. Maintain the current sequence count.
6. Update the maximum sequence length.

### Example
```python
nums = [100, 4, 200, 1, 3, 2]
Output = 4
```

Longest consecutive sequence: `[1, 2, 3, 4]`

### Complexity
- **Time:** O(n) average
- **Space:** O(n)

### Key Learnings
- Using sets for efficient membership checking.
- Identifying sequence starting points.
- Expanding consecutive sequences without sorting.
- Avoiding unnecessary repeated traversal.
- Maintaining the maximum sequence length.

**Key takeaway:** We can solve the longest consecutive sequence problem in linear time using a hash set instead of sorting.'''

#Solution
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        nums_set = set(nums)
        count=0
        max_count=0
        for  num in nums_set:
            if num -1 not in nums_set:
                value = num
                count =1

                while value + 1 in nums_set:
                    count+=1
                    value+=1
                    
            max_count = max(max_count, count)

        return max_count


