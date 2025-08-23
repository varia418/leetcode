class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        l1 = len(str1)
        l2 = len(str2)

        al = l1
        i = 1
        ans = str1

        while al > 0:
            if len(str2.replace(ans, "")) == 0 and len(str1.replace(ans, "")) == 0:
                return ans

            i += 1
            while l1 % i != 0 and i < l1:
                i += 1

            al = int(l1 / i)
            ans = str1[0:al]
            
        return ""


print(Solution().gcdOfStrings("KTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCW", "KTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCWKTSIDQPCW"))
