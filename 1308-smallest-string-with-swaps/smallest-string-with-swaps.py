
class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Union connected indices
        for a, b in pairs:
            x = find(a)
            y = find(b)

            if x != y:
                parent[x] = y

        # Group characters by connected component
        mp = {}

        for i in range(n):
            root = find(i)

            if root not in mp:
                mp[root] = []

            mp[root].append(s[i])

        # Sort characters in each group
        for root in mp:
            mp[root].sort(reverse=True)

        # Build the smallest string
        ans = []

        for i in range(n):
            root = find(i)
            ans.append(mp[root].pop())

        return "".join(ans)
