from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        items.sort(key=lambda x: x[1])
        mx = max(factor for factor, _ in items)
        
        # Count how many items have each factor
        freq = [0] * (mx + 1)
        for factor, _ in items:
            freq[factor] += 1
            
        # Add counts of all multiples to each factor (Sieve-style)
        for i in range(1, mx + 1):
            if freq[i] > 0:
                for j in range(i * 2, mx + 1, i):
                    freq[i] += freq[j]

        mn = items[0][1]
        ans = 0
        
        # Greedily buy "2-for-1" copies cheaper than 2 * mn
        for factor, price in items:  # Fixed typo: facotr -> factor
            if price >= mn * 2:
                break
            cnt = freq[factor] - 1
            take = min(cnt, budget // price)
            ans += take * 2
            budget -= take * price
            
        # Spend remaining budget on the cheapest item
        ans += budget // mn
        return ans
