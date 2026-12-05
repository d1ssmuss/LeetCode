class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for letter in s:
            stack.append(letter)
            if len(stack) >= 2:
                if abs(ord(stack[-2]) - ord(stack[-1])) == 1 or abs(ord(stack[-2]) - ord(stack[-1])) == 25:
                    stack.pop(-2)
                    stack.pop(-1)
        return ''.join(stack)
