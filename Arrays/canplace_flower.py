'''# LeetCode 605 – Can Place Flowers

**Difficulty:** Easy  
**Topics:** Array, Greedy

## Problem
Determine whether `n` new flowers can be planted in a flowerbed without violating the rule that no two flowers can be adjacent.

## Approach: Greedy

1. Traverse the flowerbed.
2. Check whether the current position is empty.
3. For the first position, check only the right neighbour.
4. For the last position, check only the left neighbour.
5. For middle positions, check both neighbours.
6. If both required neighbours are empty, plant a flower and decrement `n`.
7. Return `True` if `n` becomes zero or less.

## Complexity Analysis

- **Time Complexity:** O(n) – Traverse the flowerbed once.
- **Space Complexity:** O(1) – Modify the input array directly.

## Key Learnings
- Greedy placement strategy.
- Handling first, last and middle indices.
- Checking adjacent elements before modifying an array.
- Boundary condition handling.

## Status
Implementation completed.
'''

#solution
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:

        if len(flowerbed) == 1:
            if  flowerbed[0] == 0:
                n-=1
            return n <= 0 

        if n == 0:
            return True  

        i=0
        while  i < len(flowerbed):

            if flowerbed[i] == 0 and  i == 0 and flowerbed[i+1] == 0:
                flowerbed[i] = 1
                n-=1

            elif flowerbed[i] == 0 and i == len(flowerbed) -1 and flowerbed[i-1] == 0:
                flowerbed[i] = 1
                n-=1

            elif flowerbed[i] == 0 and i != 0 and i  != len(flowerbed)-1:
                if flowerbed[i-1] == 0 and  flowerbed[i+1] == 0:
                    flowerbed[i] = 1
                    n-=1
            i+=1
            
        return n <= 0
            