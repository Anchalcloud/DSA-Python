'''# LeetCode 719 – Find K-th Smallest Pair Distance

- **Difficulty:** Hard
- **Topics:** Binary Search, Two Pointers, Sorting, Array

## Approach: Binary Search on Answer + Two Pointers

1. Sort the input array.
2. Set the binary search range from `0` to `max(nums) - min(nums)`.
3. Calculate `mid` as the possible pair distance.
4. Use two pointers to count pairs whose distance is less than or equal to `mid`.
5. When a valid pair range is found, count multiple pairs using `right - left`.
6. If the count is at least `k`, search for a smaller distance.
7. Otherwise, search for a larger distance.
8. Return `low` after binary search converges.

## Complexity Analysis

- **Time Complexity:** O(n log D), where D is the maximum possible pair distance, excluding sorting.
- **Sorting:** O(n log n).
- **Auxiliary Space:** O(1), excluding sorting implementation details.

## Key Learnings

- Binary Search on Answer.
- Combining Binary Search with Two Pointers.
- Counting multiple valid pairs efficiently.
- Using sorted arrays to avoid checking every possible pair individually.
- Finding the smallest valid distance instead of generating and sorting all pair distances.

## Status

**Submitted on LeetCode.**'''
#solution

class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:

        nums.sort()
        low =0
        high = max(nums) - min(nums)
        while low < high :
            mid = low + (high - low)//2

            left=0
            right=1
            count=0
            while right < len(nums):

                distance = nums[right]- nums[left]

                if distance <= mid:
                    count+= right - left
                    right +=1
                else:
                    left+=1

            if count >= k :
                high = mid
            else:
                low = mid+1
        
        return low
        






