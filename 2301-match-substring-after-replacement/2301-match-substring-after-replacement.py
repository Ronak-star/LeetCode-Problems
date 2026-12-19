import collections

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        mapping = collections.defaultdict(set)

        for old, new in mappings:
            mapping[old].add(new)

        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mapping[sub[j]]:
                    match = False
                    break

            if match:  
                return True

        return False