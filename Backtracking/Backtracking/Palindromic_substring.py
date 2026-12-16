'''LeetCode 647 – Palindromic Substrings

Difficulty: Medium
Topics: Two Pointers, String, Expand Around Center

Approach

Used the Expand Around Center technique.

Created one helper function to check palindromes.

Checked two types of centres:

Odd-length: left = i, right = i

Even-length: left = i, right = i + 1

Expanded outward while both characters matched.

Incremented the count for every valid palindromic substring.

Complexity

Time Complexity: O(n²)

Space Complexity: O(1)'''

#Solution
class Solution(object):
    def countSubstrings(self, s):

        count=0
        for i in range(len(s)):
            count += self.expandAroundCenter(s, i, i) 
            count += self.expandAroundCenter(s, i , i+1)

        return count
 
    def expandAroundCenter(self, s, left, right):

        count=0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1

        return count
        
        