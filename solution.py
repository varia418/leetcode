from functools import reduce
from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # n(n + 1) / 2
        n = len(nums)
        all_nums_sum = (int)(n * (n + 1) / 2)
        arr_sum = reduce(lambda x, y: x + y, nums, 0)
        return all_nums_sum - arr_sum


print(Solution().missingNumber([3, 0, 1]))
