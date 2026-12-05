'''### LeetCode #1207 – Unique Number of Occurrences

**Difficulty:** Easy  
**Topics:** Hash Map, Set, Array

**Approach:**
- Used a dictionary to count the frequency of each number.
- Used a set to store all distinct frequency values.
- Compared the number of unique frequencies with the number of distinct array elements.
- If both counts were equal, all occurrences were unique.

**Complexity Analysis:**
- Time Complexity: O(n)
- Space Complexity: O(n)

**Key Learning:** Using a set to identify duplicate frequency values efficiently.'''

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq = {}
        for num in arr:
            if num in freq:
                freq[num]  = freq.get(num,0) + 1
            else:
                freq[num] = freq.get(num,0)

        new = set()
        for num in  freq.values():
            new.add(num)

        if len(new) == len(freq):
            return True
        else:
            return False

            

        