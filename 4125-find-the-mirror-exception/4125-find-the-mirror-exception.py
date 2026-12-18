class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        d={}
        for n in nums:
            n1=n
            s=0
            while n>0:
                r=n%10
                s=s*10+r
                n//=10
            d[n1]=s
        for p,q in d.items():
            if q not in nums:
                return p
        return -1