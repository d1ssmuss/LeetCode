from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = Counter(s)
        count = 0
        # print(min(d, key=d.get))
        while (len(d.keys()) > k):
            # найдём ключ, у которого знчение минимальное
            min_key = min(d, key=d.get)
            count += d[min_key]
            del d[min_key]
        # минимум удалений, значит минимум по значениям
        return count
