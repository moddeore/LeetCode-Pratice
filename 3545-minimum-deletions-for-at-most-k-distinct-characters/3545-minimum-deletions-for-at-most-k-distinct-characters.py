class Solution:
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        counts = sorted(freq.values(), reverse=True)

        return sum(counts[k:])