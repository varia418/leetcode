from typing import List


class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        fm = {}
        for num in arr:
            if num not in fm:
                fm[num] = 1
            else:
                fm[num] += 1

        hs = {}
        for f in fm.values():
            if f not in hs:
                hs[f] = True
            else:
                return False

        return True


print(Solution().uniqueOccurrences([1, 2]))
