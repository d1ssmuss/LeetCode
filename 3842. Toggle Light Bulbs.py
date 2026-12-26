class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        arr = []
        for i in bulbs:
            if i not in arr:
                arr.append(i)
            else:
                arr.remove(i)
        arr.sort()
        return arr
