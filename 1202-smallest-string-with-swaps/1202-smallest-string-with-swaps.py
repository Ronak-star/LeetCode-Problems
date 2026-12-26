from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        root = list(range(n))

        def find(x):
            if x != root[x]:
                root[x] = find(root[x])
            return root[x]

        def union(x, y):
            rootX, rootY = find(x), find(y)
            if rootX != rootY:
                root[rootY] = rootX

        for x, y in pairs:
            union(x, y)

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(s[i])

        for g in groups:
            groups[g].sort(reverse=True)

        return "".join(groups[find(i)].pop() for i in range(n))
