'''# LeetCode 410 — Split Array Largest Sum

**Difficulty:** Hard  
**Pattern:** Binary Search on Answer + Greedy

### Problem
Split an array into exactly `k` non-empty continuous subarrays such that the largest subarray sum is minimized.

### Approach
1. Set the binary search range:
   - `low = max(nums)`
   - `high = sum(nums)`
2. Calculate `mid` as the candidate maximum subarray sum.
3. Use greedy partitioning to check how many subarrays are needed:
   - Maintain `current_sum` and `count`.
   - Add elements while `current_sum + num <= mid`.
   - If the sum exceeds `mid`, start a new subarray and increment `count`.
4. If `count <= k`, the candidate is valid. Search for a smaller answer using `high = mid`.
5. Otherwise, search for a larger answer using `low = mid + 1`.
6. Return `low` when binary search finishes.

### Complexity
- **Time:** `O(n × log(sum(nums) - max(nums) + 1))`
- **Space:** `O(1)`

### Key Learnings
- Binary Search on Answer
- Greedy feasibility checking
- Finding minimum possible maximum
- Understanding monotonic conditions
- Reusing a candidate limit instead of generating every possible partition

### Takeaway
A difficult partitioning problem can be optimized by binary searching the answer and using a greedy algorithm to check whether each candidate is feasible.'''

#SOLUTION
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        
        low = max(nums)
        high = sum(nums)
        while low < high:
            mid = low + (high - low)//2
            
            current_sum=0
            count=1
            for num in nums:
                if current_sum + num <= mid:
                    current_sum += num
                else:
                    count+=1
                    current_sum = num

            if count <= k :
                high = mid
            else:
                low = mid+1

        return low

               