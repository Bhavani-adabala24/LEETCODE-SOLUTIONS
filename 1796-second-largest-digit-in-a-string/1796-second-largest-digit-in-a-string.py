class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for x in s:
            if x.isdigit() and (x not in l):
                l.append(x)
        sor=sorted(l)
        if len(sor)>1: 
            return int(sor[-2])
        return -1