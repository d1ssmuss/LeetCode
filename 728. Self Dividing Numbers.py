class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        arr = []
        for num in range(left, right + 1):
            b = [int(digit) != 0 and num % int(digit) == 0 for digit in str(num)]
            if all(b) == True:
                arr.append(num)
        return arr
