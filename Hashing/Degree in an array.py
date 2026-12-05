'''# LeetCode 697 – Degree of an Array

**Difficulty:** Easy  
**Topics:** Array, Hash Map

### Approach 1: Three Dictionaries
- Used three dictionaries to track the frequency, first occurrence, and last occurrence of each number.
- Found the maximum frequency (degree) of the array.
- Calculated the subarray length for every number having the maximum frequency.
- Returned the minimum length.

**Complexity:**
- Time: O(n)
- Space: O(n)

### Approach 2: Single Dictionary Optimization
- Used one dictionary to store each number as a tuple `(frequency, first_index)`.
- Updated the frequency while preserving the first occurrence index.
- Maintained the degree and minimum subarray length during traversal.
- Reset the minimum length when a new higher degree was found.

**Complexity:**
- Time: O(n)
- Space: O(n)

**Key Learning:** Reduced the number of dictionaries from three to one while maintaining linear time complexity.''' 

#Solution
class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:

        freq = {}
        min_length = float('inf')
        i=0
        degree=0
        while i < len(nums):
            
            if nums[i] not in freq:
                freq[nums[i]] = (1, i)
            else:
                freq[nums[i]] =  (freq[nums[i]][0] + 1, freq[nums[i]][1])

            current_freq = freq[nums[i]][0]
        
            length = i - freq[nums[i]][1] + 1

            if current_freq > degree:
                degree = current_freq
                min_length = length
            elif current_freq == degree:
                min_length = min(min_length, length)

            i+=1

        return min_length

        
        

        
            