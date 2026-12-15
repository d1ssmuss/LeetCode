class Solution(object):
    def winningPlayer(self, x, y):
        """
        :type x: int
        :type y: int
        :rtype: str
        """
        i = 0
        winner = "Alice"
        while (x >= 1 and y >= 4):
            i += 1
            if i % 2 == 0:
                winner = 'Bob'
            else:
                winner = 'Alice'
            x -= 1
            y -= 4
        return winner if i != 0 else 'Bob'
