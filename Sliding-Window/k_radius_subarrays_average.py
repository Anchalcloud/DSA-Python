'''## LeetCode 2090 – K Radius Subarray Averages

**Topic:** Sliding Window, Prefix/Running Sum

### Approach
- Maintained `left` and `right` pointers to represent the current window.
- Used a running sum to calculate the first window of size `2 * k + 1`.
- Calculated the average and stored it at the centre index (`left + k`).
- Slid the window by subtracting the outgoing element and adding the incoming element.
- Kept `-1` for indices that could not form a complete window.

### Complexity
- **Time Complexity:** O(n)
- **Auxiliary Space:** O(1), excluding the output array.
- **Output Space:** O(n)

### Key Learning
Learned how to maintain a running sum and efficiently slide a fixed-size window without recalculating the entire sum.'''

#Solution
class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        left=0
        right=0
        current_sum = 0
        result = [-1]* len(nums)
        while right < len(nums):
            
            current_sum += nums[right]
            right+=1

            if (right - left) == 2*k+1:
                average = current_sum // (2*k+1)
                result[left+k] = average

                current_sum -= nums[left]
                left+=1

        return result
