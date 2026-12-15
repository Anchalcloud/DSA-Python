'''# LeetCode 1346 – Check If N and Its Double Exist

**Difficulty:** Easy  
**Topics:** Array, Hash Set

## Problem
Determine whether an array contains two distinct indices `i` and `j` such that:

`arr[i] == 2 * arr[j]`

## Approach: Hash Set

1. Create an empty set named `seen`.
2. Traverse each number in the array.
3. Check whether its double (`num * 2`) already exists in the set.
4. If the number is even, check whether its half (`num // 2`) exists in the set.
5. If either condition is true, return `True`.
6. Otherwise, add the current number to the set.
7. If no valid pair is found, return `False`.

## Complexity Analysis

- **Time Complexity:** O(n) average – Set lookup and insertion take O(1) average time.
- **Space Complexity:** O(n) – The set can store up to n elements.

## Key Learnings
- Using hash sets for efficient lookups.
- Checking both double and half relationships.
- Using integer division for even numbers.
- Handling zero correctly by requiring a previously seen zero.

## Status
Implementation completed.
'''

#solution
class Solution:
    def checkIfExist(self, arr: list[int]) -> bool:
        seen = set()
        for num in arr:
            if num *2 in seen:
                return True
            
            if num%2 == 0:
                if num //2 in seen:
                    return True
           
            seen.add(num)
        return False