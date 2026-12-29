'''## LeetCode 1750 – Minimum Length of String After Deleting Similar Ends

**Difficulty:** Medium  
**Topic:** Two Pointers, String

### Approach
Used the two-pointer technique to remove matching characters from both ends of the string.

1. Initialized `left` and `right` pointers at opposite ends.
2. Checked whether the characters at both pointers were equal.
3. If equal, stored the character and skipped all consecutive occurrences of it from both ends.
4. Continued until the pointers crossed or the characters became different.
5. Returned the remaining substring length using `right - left + 1`.

### Complexity
- **Time:** O(n) — each character is visited at most once.
- **Space:** O(1) — only pointer variables were used.

### Key Learning
Practiced handling consecutive duplicate characters with two pointers without modifying the original string.'''