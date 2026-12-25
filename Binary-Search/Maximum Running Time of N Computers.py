'''# LeetCode 2141 – Maximum Running Time of N Computers

- **Difficulty:** Hard
- **Topics:** Binary Search, Greedy, Arrays

## Approach: Binary Search on Answer

Used binary search to find the maximum time for which all `n` computers can run simultaneously.

1. Set `low = 0` and `high = sum(batteries) // n`.
2. Calculate the upper midpoint to avoid an infinite loop.
3. Calculate the required energy: `mid * n`.
4. Calculate usable energy from each battery using `min(battery, mid)`.
5. If usable energy is greater than or equal to required energy, the trial time is possible, so increase `low`.
6. Otherwise, decrease `high`.
7. Return `low` when the search converges.

## Complexity Analysis

- **Time Complexity:** O(m × log S)
- **Space Complexity:** O(1)

Where:
- `m` = number of batteries.
- `S` = `sum(batteries) // n`.

## Key Learnings

- Binary Search on Answer.
- Using an upper midpoint to prevent infinite loops.
- Greedy feasibility checking.
- Understanding why each battery contributes at most `mid` energy during the trial period.

## Status

Implementation completed. Submission acceptance not yet confirmed.'''

#solution
class Solution:
    def maxRunTime(self, n: int, batteries: list[int]) -> int:
        low =0
        high = sum(batteries)//n
        while low < high:
            mid = low + (high - low+1)//2
            total =0

            requeired =  mid  * n

            for battery in batteries:
                total += min(battery, mid)
            
            if requeired <= total:
                low= mid 
            else:
                high = mid-1

        return low