class Solution:
    def canMakeSubsequence(self, s, t):
        n = len(s)
        i = j = 0

        if len(s) > len(t):
            return False

        for ch in t:
            if j < n and s[j] == ch:
                j += 1

            if i < n:
                j = max(j, i + 1)

                if s[i] == ch:
                    i += 1

            if j == n:
                return True

        return False