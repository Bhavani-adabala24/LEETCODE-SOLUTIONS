class Solution:
    def sumBase(self, n: int, k: int) -> int:
        sum = 0
        while n > 0:
            r = n % k
            sum += r
            n //= k
        return sum