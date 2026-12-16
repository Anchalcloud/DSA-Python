'''### LeetCode #205 – Isomorphic Strings

**Difficulty:** Easy  
**Topics:** Hash Map, String

**Approach:**
- Used two dictionaries to maintain bidirectional character mappings.
- `s_to_t` maps characters from the first string to the second.
- `t_to_s` ensures that two different characters cannot map to the same character.
- Checked mapping consistency while traversing both strings.

**Complexity Analysis:**
- Time Complexity: O(n)
- Space Complexity: O(k), where k is the number of distinct characters.

**Key Learning:** Bidirectional mapping ensures a one-to-one relationship between characters.'''

#solution
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        s_to_t = {}
        t_to_s = {}

        i=0
        while i < len(s)  and i<  len(t):
            if s[i] not in s_to_t:
                s_to_t[s[i]] = t[i]
            else:
                if t[i] != s_to_t[s[i]]:
                    return False
            i+=1

        j=0
        while j < len(s) and j < len(t):
            if t[j] not in t_to_s:
                t_to_s[t[j]] = s[j]
            else:
                if s[j] != t_to_s[t[j]]:
                    return False
                
            j+=1
        
        return True

        

         