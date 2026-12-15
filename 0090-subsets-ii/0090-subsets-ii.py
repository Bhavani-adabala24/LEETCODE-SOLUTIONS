class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        l=[[]]
        nums=sorted(nums)
        for i in nums:
            for j in range(len(l)):
                if (l[j]+[i] not in l) and ((l[j]+[i])[::-1] not in l):
                    l.append(l[j]+[i])
        return l