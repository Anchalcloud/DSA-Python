'''## LeetCode 1870 – Minimum Speed to Arrive on Time

**Difficulty:** Medium  
**Topics:** Binary Search on Answer, Greedy, Math

### Approach
- Used Binary Search on Answer to find the minimum valid train speed.
- Set the search range from `1` to `10^7`.
- For every train except the last, rounded travel time up using `ceil()` because the next train departs at the next full hour.
- Calculated the last train's travel time without rounding.
- Checked whether the total journey time was within the given `hour`.
- If the speed was sufficient, searched for a smaller speed; otherwise, increased the speed.
- Returned `-1` if reaching on time was impossible.

### Complexity
- **Time:** \(O(n \log 10^7)\)
- **Space:** \(O(1)\)

### Key Learnings
- Binary Search on Answer for minimizing a feasible value.
- Handling waiting time and rounding using `ceil()`.
- Separating the last train's travel time from the previous trains.
- Checking feasibility before starting binary search.

**Status:** Solved and submitted.'''

#solution
import math
class Solution:
    def minSpeedOnTime(self, dist: list[int], hour: float) -> int:

        if hour <= len(dist) - 1:
            return -1

        low = 1
        high = 10**7
        while  low  < high:
            mid  = low  + (high - low)//2

            speed_sum =0
            for i in range(len(dist) - 1):
                speed_sum += math.ceil(dist[i]/mid)

            speed_sum+= dist[-1]/mid

            if  speed_sum <= hour:
                high =  mid
            else:
                low = mid+1

        return low
