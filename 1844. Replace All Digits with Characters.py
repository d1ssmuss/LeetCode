class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        alphabet = 'abcdefghijklmnopqrstuvwxyz'
        new_s = ""
        for x in range(0, len(s), 2):
            # print(s[x:x + 2])
            if len(s[x:x + 2]) == 2:
                new_s += s[x:x + 2][0] + chr(ord(s[x:x + 2][0]) + int(s[x:x + 2][1]))
            else:
                new_s += s[x:x + 2][0]
        return new_s


print(Solution().replaceDigits('a1c1e1'))
print(Solution().replaceDigits('a1b2c3d4e'))
