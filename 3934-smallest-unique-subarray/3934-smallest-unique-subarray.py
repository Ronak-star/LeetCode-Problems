from typing import List

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        BASE = 1000003
        MOD = 1000000007

        n = len(nums)
        h = [0] * (n + 1)
        p = [0] * (n + 1)
        p[0] = 1

        # Precompute prefix hashes and powers of BASE
        for i in range(n):
            h[i + 1] = (h[i] * BASE + nums[i]) % MOD
            p[i + 1] = (p[i] * BASE) % MOD

        def check(length):
            cnt = {}
            for i in range(n - length + 1):
                j = i + length
                val = (h[j] - h[i] * p[length]) % MOD
                cnt[val] = cnt.get(val, 0) + 1

            for v in cnt.values():
                if v == 1:
                    return True
            return False

        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if check(mid):
                right = mid
            else:
                left = mid + 1

        return left
