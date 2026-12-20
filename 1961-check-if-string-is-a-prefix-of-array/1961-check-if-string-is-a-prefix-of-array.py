class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)

        for word in words:
            for char in word:
                if i < n and char == s[i]:
                    i += 1
                else:
                    return False
            
            if i == n:
                return True
        return False