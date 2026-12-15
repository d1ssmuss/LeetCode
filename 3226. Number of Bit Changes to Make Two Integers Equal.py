class Solution(object):
    def minChanges(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        if n < k:
            return -1
        else:
            bin_n = bin(n)[2:]
            bin_k = bin(k)[2:].zfill(len(bin_n))
            # return bin_n, bin_k
            c = 0
            for i in range(len(bin_k)):
                if bin_n[i] == '1' and bin_k[i] == '0':
                    c += 1
                elif bin_n[i] == '0' and bin_k[i] == '1':
                    return -1
            return c
