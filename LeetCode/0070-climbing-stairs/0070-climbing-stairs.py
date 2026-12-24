class Solution:
    def climbStairs(self, n: int) -> int:
        a = 1
        b = 2
        if n == 1:
            return a
        for i in range(3, n + 1):
            sum = a + b
            a = b
            b = sum
        return b