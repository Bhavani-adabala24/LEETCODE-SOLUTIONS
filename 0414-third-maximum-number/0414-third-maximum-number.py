class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums=sorted(list(set(nums)))[-3:]
        if len(nums)==3:
            return nums[-3]
        return nums[-1]
