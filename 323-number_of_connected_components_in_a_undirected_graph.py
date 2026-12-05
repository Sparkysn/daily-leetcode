"""

323. Number of Connected Components in an Undirected Graph
Solved
Medium

Topics
conpanies icon
Companies
You have a graph of n nodes labeled from 0 to n - 1. You are given an integer n and an array edges where edges[i] = [ai, bi] indicates that there is an edge between ai and bi in the graph.

Return the number of connected components in the graph.

 

Example 1:


Input: n = 5, edges = [[0,1],[1,2],[3,4]]
Output: 2
Example 2:


Input: n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]
Output: 1
 

Constraints:

1 <= n <= 2000
1 <= edges.length <= 5000
edges[i] = [ai, bi]
ai != bi
There are no repeated edges.
"""

# time: O(V+E), V = n, E = len(edges)
# space: O(V+E)
# DFS

class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        # build what list of end that the start is connected to 
        adj = [[] for _ in range(n)]
        for a,b in edges:
            # add both directions
            adj[a].append(b)
            adj[b].append(a)

        # track visited vertices
        visited = [False] * n

        def dfs(node: int) -> None:
            visited[node] = True
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs(neighbor)
        
        components = 0
        for i in range(n):
            if not visited[i]:
                components += 1
                dfs(i)
        
        return components

# time: O(E) , go through all edges
# space: O(V) , 2 arrays
# union find


class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        representative = list(range(n))
        size = [1] * n

        def find(v: int) -> int:
            # follow bosses up till we reach top boss
            if v == representative[v]:
                return v
            # path compression
            representative[v] = find(representative[v])
            return representative[v]

        def combine(v1: int, v2: int) -> int:
            r1, r2 = find(v1), find(v2)
            # same group already
            if r1 == r2:
                return 0
            # attach smaller to bigger group
            if size[r1] > size[r2]:
                size[r1] += size[r2]
                representative[r2] = r1
            else:
                size[r2] += size[r1]
                representative[r1] = r2
            # merge 2 groups into 1
            return 1
        # start with n groups
        components = n
        for a, b in edges:
            # each successful merge removes a group
            components -= combine(a,b)
        
        return components


