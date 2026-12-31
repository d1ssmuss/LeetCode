class Solution:
    def countKConstraintSubstrings(self, s: str, k: int) -> int:
        count = 0
        for i in range(len(s)):
            for j in range(i, len(s)):
                # print(s[i:j + 1])
                r = s[i:j + 1]
                if r.count('1') <= k or r.count('0') <= k:
                    count += 1
        return count
