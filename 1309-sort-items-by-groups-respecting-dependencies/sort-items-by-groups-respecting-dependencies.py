
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, size):
            q = deque(i for i in range(size) if indegree[i] == 0)
            result = []

            while q:
                u = q.popleft()
                result.append(u)

                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return result if len(result) == size else []

        group_order = topo_sort(group_graph, group_indegree, m)
        if not group_order:
            return []

        item_order = topo_sort(item_graph, item_indegree, n)
        if not item_order:
            return []

        group_items = [[] for _ in range(m)]

        for item in item_order:
            group_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(group_items[g])

        return result
