from collections import Counter

class Solution:
    def maxDifference(self, s: str) -> int:
        counts = Counter(s)
        frequencies = list(counts.values())

        if not frequencies:
            return 0

        max_odd = 0
        min_even = float('inf')
        found_odd = False
        found_even = False

        for freq in frequencies:
            if freq % 2 == 1:
                max_odd = max(max_odd, freq)
                found_odd = True
            else:
                min_even = min(min_even, freq)
                found_even = True

        if not found_odd or not found_even:
            return 0

        return max_odd - min_even