class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        l=[[]]
        for i in nums:
            for j in range(len(l)):
                l.append(l[j]+[i])
        return l