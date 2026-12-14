class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        c=0
        for i in range(len(nums)-1):
            if nums[i]>sum(nums[i+1:])/(len(nums)-1-i):
                c+=1
        return c