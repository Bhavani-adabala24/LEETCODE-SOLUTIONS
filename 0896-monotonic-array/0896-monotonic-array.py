class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        nums1=sorted(nums)
        if (nums==nums1)or(nums==nums1[::-1]):
            return True
        return False