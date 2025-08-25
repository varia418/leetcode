from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        non_zero_indices = []
        for i in range(len(nums)):
            if nums[i] != 0:
                non_zero_indices.append(i)

        for i in range(len(nums)):
            if i < len(non_zero_indices):
                nums[i] = nums[non_zero_indices[i]]
            else:
                nums[i] = 0
