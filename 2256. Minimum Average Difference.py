class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        s_0 = 0
        s = sum(nums)
        n = len(nums)
        min_average_difference = float('inf')
        min_index = float('inf')

        for i in range(n - 1):
            s_0 += nums[i]
            s -= nums[i]
            res = abs(s_0 // (i + 1) - s // (n - i - 1))
            if res < min_average_difference:
                min_average_difference = res
                min_index = i
            print(min_average_difference, min_index)
        else:
            res = abs(sum(nums) // n)
            if res < min_average_difference:
                min_average_difference = res
                min_index = n - 1
            print(min_average_difference, min_index)
        return min_index
