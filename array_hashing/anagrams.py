from collections import Counter

class Solution:
    def is_anagram(self, s: str, t: str) -> bool:
        # with Counter
        # if len(s) != len(t):
        #     return False

        # return Counter(s) == Counter(t)

        # without Counter
        if len(s) != len(t):
            return False

        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1

        for c in countS:
            if countS[c] != countT.get(c, 0):
                return False
        return True

sol = Solution()
print(sol.is_anagram('racecar', 'carrace'))
