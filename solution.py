class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        l1 = len(word1)
        l2 = len(word2)
        ans = ""

        while i < l1:
            ans += word1[i]
            if i < l2:
                ans += word2[i]
            i += 1
            
        ans += word2[i:]

        print(ans)
        return ans

Solution().mergeAlternately("abc", "pqr")