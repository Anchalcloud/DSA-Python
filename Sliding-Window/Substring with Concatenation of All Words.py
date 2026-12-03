'''LeetCode 30 — Substring with Concatenation of All Words

Pattern: Sliding Window + Hash Map (Frequency Counting)

Approach

Build word_count to store the required frequency of each word.

Use window_count to track the frequency of words in the current window.

Process the string using chunks of word_length.

Try all possible starting offsets from 0 to word_length - 1.

If an invalid word is encountered, clear the current window and move left forward.

If a word appears more times than required, shrink the window from the left.

When the window contains all required words with matching frequencies, record its starting index.

After finding a valid window, shrink by one word to allow overlapping results.

Complexity

Time: (O(n \times k)) in a straightforward implementation using dictionary comparisons, where n is the length of s and k is the number of words.

Space: (O(m)), where m is the number of distinct words.

Key Learning

Frequency maps help compare required and actual word occurrences.

Word-sized sliding windows require checking different starting offsets.

Invalid words reset the current window.

Shrinking the window handles excess frequencies and overlapping matches.'''

#Solution
class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
       
        word_length= len(words[0])
        total_length = word_length * len(words)
        result=[]

        word_count={}
        window_count={}

        for w in words:
            word_count[w] = word_count.get(w, 0) + 1

        for i in range(word_length):
            left = i
            right = i
            count=0
            window_count = {}
            
            while right + word_length <= len(s):
                word = s[right:right + word_length]
                right+= word_length
                window_count[word] = window_count.get(word, 0) + 1

                if word  in word_count:
                    count+=1

                if word not in word_count:
                    window_count.clear()
                    left = right
                    count=0
                else:

                    while window_count[word] > word_count[word]:
                        left_word = s[left:left + word_length]
                        window_count[left_word] -= 1
                        count-=1
                        left += word_length
        
                if count == len(words):
                    result.append(left)
        return result

