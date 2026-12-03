
# Problem: Container With Most Water
# LeetCode: https://leetcode.com/problems/container-with-most-water/
# Topic: Arrays, Two Pointers
# Approach: Two Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution(object):
    def maxArea(self, height):
        
        result = 0
        left = 0
        right = len(height) - 1

        while left < right:
            area = min(height[left], height[right]) * (right - left)
            result = max(area, result)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return result
