'''### LeetCode #763 – Partition Labels

**Difficulty:** Medium  
**Topics:** Greedy, Hash Map, String

**Approach:**
- Used a dictionary to store the last occurrence of every character.
- Traversed the string again to determine partition boundaries.
- Maintained the farthest required ending index using `max()`.
- When the current index reached the partition boundary, calculated and stored its length.
- Started the next partition immediately after the previous boundary.

**Complexity Analysis:**
- Time Complexity: O(n)
- Space Complexity: O(1), because the character set is bounded.

**Key Learning:** Greedy partitioning using last-occurrence indices to ensure each character belongs to only one partition.'''

#solution
class Solution:
    def partitionLabels(self, s: str) -> list[int]:

        result = []
        dict_1 = {}
        i=0
        while i < len(s):
            dict_1[s[i]] = i
            i+=1
        
        i=0
        left=0
        right =0
        while i < len(s):

            right = max(right,  dict_1[s[i]])

            if i == right:
                partition = s[left:right+1]
                result.append(len(partition))
                left = right+1
            i+=1
        return result

    