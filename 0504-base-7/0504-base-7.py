class Solution:
    def convertToBase7(self, num: int) -> str:
        s=""
        r=0
        nums=abs(num)
        while nums>0:
            r=nums%7
            s=str(r)+s
            nums//=7
        if num<0:
            return "-"+s
        elif num==0:
            return "0"
        return s
