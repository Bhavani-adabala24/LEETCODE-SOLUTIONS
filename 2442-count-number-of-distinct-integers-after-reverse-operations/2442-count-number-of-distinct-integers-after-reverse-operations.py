class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        nums1=[]
        for x in nums:
            nums1.append(int(str(x)[::-1]))
        nums=nums+nums1
        return len(set(nums))