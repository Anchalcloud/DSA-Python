'''## LeetCode 2300 – Successful Pairs of Spells and Potions

**Difficulty:** Medium  
**Topics:** Binary Search, Sorting, Arrays

### Problem
Find the number of successful potions for each spell, where:

`spell * potion >= success`

### Approach
1. Sort the potions array.
2. Iterate through each spell.
3. Apply binary search to find the first potion that satisfies the success condition.
4. If the first successful potion is at index `low`, calculate the count using `len(potions) - low`.
5. Append the count to the answer array.

### Python Solution

```python
class Solution:
    def successfulPairs(self, spells, potions, success):
        potions.sort()
        ans = []

        for spell in spells:
            low = 0
            high = len(potions)

            while low < high:
                mid = low + (high - low) // 2

                if spell * potions[mid] >= success:
                    high = mid
                else:
                    low = mid + 1

            count = len(potions) - low
            ans.append(count)

        return ans
```

### Complexity
- Time: O(n log n + m log n)
- Space: O(m) for the answer array, excluding sorting space.

### Key Learnings
- Binary Search on sorted arrays.
- Lower Bound Binary Search.
- Finding the first valid index.
- Optimizing nested loops.

**Status:** Solved.'''