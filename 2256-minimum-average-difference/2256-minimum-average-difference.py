
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        l=[]
        n=len(nums)
        total=sum(nums)
        s1=0
        for i in range(n-1):
            s1+=nums[i]
            s2=total-s1
            l.append(abs(s1//(i+1)-s2//(n-i-1)))
        s1+=nums[n-1]
        l.append(s1//n)
        return l.index(min(l))
