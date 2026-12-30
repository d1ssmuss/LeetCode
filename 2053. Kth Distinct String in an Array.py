from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = Counter(arr)
        print(d)
        s = []
        for letter in arr:
            if d[letter] == 1:
                s.append(letter)
        return s[k - 1] if k - 1 <= len(s) and len(s) != 0 else ''
