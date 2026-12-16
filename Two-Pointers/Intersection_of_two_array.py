'''LeetCode 349 — Intersection of Two Arrays

Approach: Sorting + Two Pointers

Sort both input arrays.

Initialize two pointers, one for each array.

Compare the elements:

If equal, add the value to the result if it is not already present.

If the first element is smaller, move the first pointer forward.

Otherwise, move the second pointer forward.

Continue until either pointer reaches the end.

Return the result containing distinct common elements.

Time Complexity: O(n log n + m log m)

Space Complexity: O(n + m) for sorted copies and the result.

Key Learning:

Sorting enables efficient comparison between two arrays.

Two pointers eliminate the need for nested loops.

A result-list check prevents duplicate values.

Set intersection is another possible solution using hashing.

Pattern: Sorting + Two Pointers + Duplicate Handling'''

#solution
class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums_1 = sorted(nums1)
        nums_2= sorted(nums2)
        result=[]
        left=0
        right=0
        while left < len(nums_1) and right < len(nums_2):
            if nums_1[left] == nums_2[right]:
                if  len(result) == 0 or  result[-1] != nums_1[left]:
                   result.append(nums_1[left])
                left+=1
                right+=1

            elif nums_1[left] < nums_2[right]:
                left+=1
            else:
                right+=1

        return result

