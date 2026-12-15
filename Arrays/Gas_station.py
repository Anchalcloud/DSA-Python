'''## LeetCode 134 – Gas Station

**Difficulty:** Medium  
**Topic:** Greedy, Arrays

### Approach: Greedy Algorithm

Solved the Gas Station problem using a greedy approach.

- Maintained `total_gas` and `total_cost` to check whether completing the circular journey is possible.
- Used `tank` to track the remaining petrol while travelling between stations.
- If `tank` became negative, the current starting candidate was invalid.
- Updated `start = i + 1` to try the next possible starting station.
- Reset `tank = 0` to begin a fresh attempt.
- Finally, compared total gas with total cost:
  - If `total_gas < total_cost`, returned `-1`.
  - Otherwise, returned the valid starting index.

### Complexity Analysis

- **Time Complexity:** O(n) – traversed the stations once.
- **Space Complexity:** O(1) – used constant extra space.

### Key Learnings

- Understanding greedy elimination.
- Tracking cumulative resources.
- Identifying impossible starting points.
- Using a global feasibility condition to validate the result.

**Status:** Accepted on LeetCode.'''

#solution
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        total_gas=0
        total_cost = 0
        tank =0
        start =0
        i=0
        while i < len(gas) :
            
            total_gas += gas[i]
            total_cost += cost[i]
            tank =  tank + gas[i] - cost[i]

            if tank < 0:
                start =  i +1
                tank =0
            
            i+=1
            
        if total_gas >= total_cost:
            return start
        else:
            return -1

            
            