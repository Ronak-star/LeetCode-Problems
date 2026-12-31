class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            v = lights[i]
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        
        diff[n] += 1

        is_lit = 0
        length = 0
        ans = 0

        for i in range(n + 1):
            is_lit += diff[i]
            if is_lit > 0:
                ans += (length + 2) // 3
                length = 0
            else:
                length += 1
        return ans