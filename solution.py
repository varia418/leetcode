from typing import List


class Solution:
    def reverseWords(self, s: str) -> str:
        word = ""
        ans = ""
        i = len(s) - 1
        while i >= 0:
            if s[i] == ' ':
                ans = ans + (' ' if len(word) > 0 else '') + word
                word = ""
            else:
                word = s[i] + word

            i -= 1

        ans = ans + (' ' if len(word) > 0 else '') + word
        return ans[1:]
