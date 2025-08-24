from typing import List


class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = ['a', 'e', 'i', 'o', 'u']
        vowelIndices = []

        for i in range(len(s)):
            if s[i].lower() in vowels:
                vowelIndices.append(i)

        if len(vowelIndices) == 0:
            return s

        ans = s
        l = len(vowelIndices) - 1
        for i in range(len(vowelIndices)):
            ans = ans[:vowelIndices[i]] + s[vowelIndices[l-i]] + ans[vowelIndices[i] + 1:]

        return ans


print(Solution().reverseVowels("IceCreAm"))
