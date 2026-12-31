class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d={}
        for x in edges:
            for y in x:
                if y in d:
                    d[y]+=1
                else:
                    d[y]=1
        for p,q in d.items():
            if q%len(edges)==0:
                return p
