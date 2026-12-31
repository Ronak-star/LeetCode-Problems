class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        frequency_map = {}

        for string in arr:
            frequency_map[string] = frequency_map.get(string, 0) + 1
        
        for string in arr:
            if frequency_map[string] == 1:
                k -= 1
            if k == 0:
                return string
        
        return ""