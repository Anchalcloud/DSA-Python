'''LeetCode 239 — Sliding Window Maximum

Pattern: Sliding Window + Monotonic Deque

Approach

Maintain a deque of indices rather than storing values directly.

Remove indices from the front when they fall outside the current window.

Remove indices from the back while their corresponding values are smaller than or equal to the current element.

Append the current index to the deque.

Once the first complete window is formed, the front of the deque represents the index of the maximum element.

Append that maximum value to the result.

Complexity

Time: (O(n)) — each index is added and removed at most once.

Space: (O(k)) for the deque, excluding the result.

Key Learning

A monotonic decreasing deque maintains maximum candidates efficiently.

Storing indices makes it possible to identify expired elements.

Each element is processed a constant number of times, giving linear time complexity.'''

#Solution
from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
       
        dq = deque()
        result=[]
        left=0
        right=0
        while right < len(nums):
            
            while dq and nums[dq[-1]] < nums[right]:
                dq.pop()
            
            dq.append(right)

            if dq[0] < left:
                dq.popleft()

            if right >= k-1:
                result.append(nums[dq[0]])
                left+=1
                
            right+=1
        return result

            
        