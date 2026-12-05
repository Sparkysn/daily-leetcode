"""

261. Graph Valid Tree
Solved
Medium

Topics
conpanies icon
Companies

Hint
You have a graph of n nodes labeled from 0 to n - 1. You are given an integer n and a list of edges where edges[i] = [ai, bi] indicates that there is an undirected edge between nodes ai and bi in the graph.

Return true if the edges of the given graph make up a valid tree, and false otherwise.

 

Example 1:


Input: n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]
Output: true
Example 2:


Input: n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]
Output: false
 

Constraints:

1 <= n <= 2000
0 <= edges.length <= 5000
edges[i].length == 2
0 <= ai, bi < n
ai != bi
There are no self-loops or repeated edges.
"""

# time: O(E)
# space: O(V)
# union-find

class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        representative = list(range(n))
        size = [1] * n
        # tree with n nodes needs to have n-1 edges
        if len(edges) != n -1:
            return False
        
        def find(v: int) -> int:
            if representative[v] == v:
                return v
            representative[v] = find(representative[v])
            return representative[v]
        def combine(v1:int, v2:int) -> bool:
            r1, r2 = find(v1), find(v2)
            if r1 == r2:
                # cyclic means not tree
                return False
            if size[r1] > size[r2]:
                size[r1] += size[r2]
                representative[r2] = r1
            else:
                size[r2] += size[r1]
                representative[r1] = r2
            return True
        
        components = n
        for a,b in edges:
            if not combine(a,b):
                return False
            components -= 1
        return components == 1


# time: O(E+V)
# space: O(E+V)
# DFS

class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        adj = [[] for _ in range(n)]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        parents = {0: -1}
        stack = [0]
        while stack:
            node = stack.pop()
            for nb in adj[node]:
                # same edge walked backwards
                if nb == parents[node]:
                    continue
                # other DFS search visited the same node before, hence cyclic
                if nb in parents:
                    return False
                # new edge
                parents[nb] = node
                stack.append(nb)
        return len(parents) == n
            
# time: O(V)
# space: O(V)
# DFS optimised

class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        # see if cyclic
        if len(edges) != n-1:
            return False
        adj = [[] for _ in range(n)]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        seen = {0}
        stack = [0]
        while stack:
            node = stack.pop()
            for nb in adj[node]:
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        return len(seen) == n
        
