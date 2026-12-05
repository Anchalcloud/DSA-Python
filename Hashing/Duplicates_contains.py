'''# LeetCode 219 – Contains Duplicate II

**Difficulty:** Easy  
**Topics:** Array, Hash Map, Sliding Window

### Approach: Hash Map with Latest Index
- Traversed the array once.
- Used a dictionary to store each number and its most recent index.
- Checked whether the current number already existed in the dictionary.
- Calculated the absolute difference between the current index and the previously stored index.
- Returned `True` if the difference was less than or equal to `k`.
- Updated the dictionary with the latest index when necessary.

**Complexity:**
- Time: O(n)
- Space: O(n)

**Key Learning:** Used a hash map to track previous occurrences and efficiently detect duplicates within a given index distance.'''

#solution
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
        dict_new = {}
        i=0
        while i < len(nums):
            
            if nums[i] in  dict_new: 
                if abs( dict_new[nums[i]][1] - i) <= k:
                    return True

            dict_new[nums[i]] = (nums[i] , i)

            i +=1
        return False
            
        