from typing import List


class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        count = 0
        freq_map: dict[int, int] = {}

        for num in nums:
            complement = k - num

            if complement in freq_map and freq_map[complement] > 0:
                count += 1
                freq_map[complement] -= 1
            else:
                if num in freq_map:
                    freq_map[num] += 1
                else:
                    freq_map[num] = 1

        return count


nums = [1, 2, 3, 4]
k = 5
print(Solution().maxOperations(nums, k))
