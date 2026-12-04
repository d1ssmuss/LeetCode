class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        num = str(n)
        x = str(x)
        return True if x in num and num[0] != x else False
