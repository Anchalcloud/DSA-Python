'''## LeetCode 485 – Max Consecutive Ones

**Topic:** Array, Counting

### Approach
- Traversed the binary array once.
- Maintained a `count` variable to track consecutive ones.
- Incremented the count whenever the current element was `1`.
- Reset the count to `0` whenever a `0` was encountered.
- Updated `max_count` whenever a longer sequence was found.

### Complexity
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)

### Key Learning
Practised tracking consecutive elements using a running counter and maintaining the maximum value during a single traversal.'''

#solution
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        
        count=0
        max_count=0
        i=0
        while  i < len(nums):
            if nums[i] == 1:
                count+=1
            else:
                count=0

            max_count = max(max_count, count)
            i+=1
        return max_count