from typing import List


class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = ['a', 'e', 'i', 'o', 'u']
        s_list = list(s)
        l, r = 0, len(s) - 1

        while l < r:
            while s[l].lower() not in vowels and l < r:
                l += 1

            while s[r].lower() not in vowels and r > l:
                r -= 1

            if l == r:
                return ''.join(s_list)

            c = s_list[l]
            s_list[l] = s_list[r]
            s_list[r] = c
            l += 1
            r -= 1

        return ''.join(s_list)


print(Solution().reverseVowels("ai"))
