
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        gg = defaultdict(list)
        ig = defaultdict(list)

        gd = [0] * m
        idg = [0] * n

        for i in range(n):
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    ig[j].append(i)
                    idg[i] += 1
                else:
                    gg[group[j]].append(group[i])
                    gd[group[i]] += 1

        def topo(graph, degree, size):
            q = deque(i for i in range(size) if degree[i] == 0)
            ans = []

            while q:
                x = q.popleft()
                ans.append(x)

                for y in graph[x]:
                    degree[y] -= 1
                    if degree[y] == 0:
                        q.append(y)

            return ans if len(ans) == size else []

        groups = topo(gg, gd, m)
        items = topo(ig, idg, n)

        if not groups or not items:
            return []

        result = []
        temp = defaultdict(list)

        for i in items:
            temp[group[i]].append(i)

        for g in groups:
            result += temp[g]

        return result
