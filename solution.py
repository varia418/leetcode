from typing import List


class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        max_no_candies = max(candies)
        ans = [False for i in range(len(candies))]
        
        for i in range(len(candies)):
            if candies[i] + extraCandies >= max_no_candies:
                ans[i] = True
        return ans


candies = [2, 3, 5, 1, 3]
extraCandies = 3
print(Solution().kidsWithCandies(candies, extraCandies))
