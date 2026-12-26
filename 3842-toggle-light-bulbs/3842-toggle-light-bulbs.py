class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        l1=[]
        for x in bulbs:
            if x in d:
                d[x]+=1
            else:
                d[x]=1
        for p,q in d.items():
            if q%2==1:
                l1.append(p)
        return sorted(l1)
