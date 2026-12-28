'''## LeetCode 1629 – Slowest Key

**Difficulty:** Easy  
**Topics:** Array, String

### Problem
Find the key that had the longest press duration. If multiple keys have the same maximum duration, return the lexicographically largest key.

### Approach
1. Initialize the maximum duration using the first key's release time.
2. Store the first key as the initial answer.
3. Calculate each subsequent key's duration using the difference between consecutive release times.
4. Update the maximum duration and corresponding key.
5. If two durations are equal, compare their characters and select the lexicographically larger key.
6. Return the final key.

### Python Solution

```python
class Solution:
    def slowestKey(self, releaseTimes, keysPressed):
        max_duration = releaseTimes[0]
        ans = keysPressed[0]

        i = 1
        while i < len(releaseTimes):
            duration = releaseTimes[i] - releaseTimes[i - 1]

            if duration > max_duration:
                max_duration = duration
                ans = keysPressed[i]

            elif duration == max_duration and keysPressed[i] > ans:
                ans = keysPressed[i]

            i += 1

        return ans
```

### Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)

### Key Learnings
- Difference between consecutive array elements.
- Tracking maximum duration.
- Lexicographical character comparison.
- Handling equal maximum values.

**Status:** Solved and Accepted.'''