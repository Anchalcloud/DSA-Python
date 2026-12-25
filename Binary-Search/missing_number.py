'''# LeetCode 268 – Missing Number

**Difficulty:** Easy
**Topics:** Array, Math, Binary Search, Bit Manipulation

## Problem

Given an array containing `n` distinct numbers from the range `[0, n]`, find the one number that is missing.

## Approach 1: Brute Force

1. Find the length of the array.
2. Iterate through the range from `0` to `n`.
3. Check whether each number exists in the array.
4. Return the number that is missing.

**Complexity:**

- Time: O(n²)
- Space: O(1)

## Approach 2: Mathematical Sum (Optimized)

1. Calculate the expected sum of numbers from `0` to `n` using:

   `n * (n + 1) // 2`

2. Calculate the actual sum using `sum(nums)`.

3. Subtract the actual sum from the expected sum.

4. The difference gives the missing number.

**Complexity:**

- Time: O(n)
- Space: O(1)

## Key Learnings

- Applying mathematical formulas to array problems.
- Improving brute-force solutions.
- Using array length to determine the expected number range.
- Achieving linear time with constant extra space.

## Status

Accepted – Mathematical Sum Approach.'''

#solution
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        natural_sum = n * (n+1)//2

        return natural_sum - total