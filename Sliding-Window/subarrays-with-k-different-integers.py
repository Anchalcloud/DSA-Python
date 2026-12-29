'''## LeetCode 992 – Subarrays with K Different Integers

**Difficulty:** Hard  
**Topic:** Sliding Window, Hash Map, Two Pointers

### Approach
Used the **At Most K** sliding-window technique to count subarrays with at most `k` distinct integers.

1. Maintained a frequency dictionary to track elements in the current window.
2. Expanded the window using the `right` pointer.
3. Shrunk the window using the `left` pointer whenever the number of distinct integers exceeded `k`.
4. Counted valid subarrays ending at each position using `right - left + 1`.
5. Calculated exactly `k` distinct integers using:

   `AtMost(k) - AtMost(k - 1)`

### Complexity
- **Time:** O(n) — each pointer traverses the array at most once per helper call.
- **Space:** O(n) — frequency dictionary in the worst case.

### Key Learning
Learned how to transform an exactly-K counting problem into two at-most-K sliding-window calculations.'''