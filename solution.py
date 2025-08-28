from typing import List

from sympy import Array


class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        ans: List[List[int]] = [[], []]
        hm1 = {}
        hm2 = {}
        differences = set()

        for num in nums1:
            hm1[num] = True
        for num in nums2:
            hm2[num] = True
            if num not in hm1:
                differences.add(num)

        ans[1] = list(differences)
        differences = set()

        for num in nums1:
            if num not in hm2:
                differences.add(num)

        ans[0] = list(differences)
        return ans


nums1 = [1, 2, 3]
nums2 = [2, 4, 6]
print(Solution().findDifference(nums1, nums2))
