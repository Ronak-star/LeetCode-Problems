class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = [False] * 101

        for bulb in bulbs:
            on[bulb] = not on[bulb]
        
        ans = []
        for i in range(1, 101):
            if on[i]:
                ans.append(i)
        return ans