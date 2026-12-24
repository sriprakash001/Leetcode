class Solution:
    def pivotInteger(self, n: int) -> int:
        m = n+1
        n  = n*m//2
        x = math.isqrt(n)
        if  x * x == n:
            return int(x)
        else:
            return -1