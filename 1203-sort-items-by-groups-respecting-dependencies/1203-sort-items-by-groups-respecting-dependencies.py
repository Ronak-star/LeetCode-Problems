import collections
from typing import List


class Solution:

  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    # 1. Assign unique group ids to items with no group (-1)
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    # 2. Initialize graphs and indegrees
    item_graph = collections.defaultdict(list)
    item_indegree = [0] * n
    group_graph = collections.defaultdict(list)
    group_indegree = [0] * group_id

    # 3. Build graphs and indegrees
    for i in range(n):
      for prev in beforeItems[i]:
        item_graph[prev].append(i)
        item_indegree[i] += 1
        if group[i] != group[prev]:
          group_graph[group[prev]].append(group[i])
          group_indegree[group[i]] += 1

    # 4. Helper for Topo Sort
    def topo_sort(graph, indegree):
      ans = []
      queue = collections.deque(
          [node for node in range(len(indegree)) if indegree[node] == 0]
      )
      while queue:
        curr = queue.popleft()
        ans.append(curr)
        for neighbor in graph[curr]:
          indegree[neighbor] -= 1
          if indegree[neighbor] == 0:
            queue.append(neighbor)
      return ans if len(ans) == len(indegree) else []

    # 5. Topo sort items and groups
    item_order = topo_sort(item_graph, item_indegree)
    group_order = topo_sort(group_graph, group_indegree)
    if not item_order or not group_order:
      return []

    # 6. Group items and build final answer
    ordered_groups = collections.defaultdict(list)
    for item in item_order:
      ordered_groups[group[item]].append(item)

    ans = []
    for g in group_order:
      ans.extend(ordered_groups[g])
    return ans
