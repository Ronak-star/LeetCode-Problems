class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        n = len(s)
        ans = 0

        for i in range(n):
            c = ord(s[i]) - 97
            ans += (i - last[c]) * (n - i)
            last[c] = i

        
        return ans