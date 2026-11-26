"""
542. 01 Matrix
Solved
Medium

Topics
conpanies icon
Companies
Given an m x n binary matrix mat, return the distance of the nearest 0 for each cell.

The distance between two cells sharing a common edge is 1.

 

Example 1:


Input: mat = [[0,0,0],[0,1,0],[0,0,0]]
Output: [[0,0,0],[0,1,0],[0,0,0]]
Example 2:


Input: mat = [[0,0,0],[0,1,0],[1,1,1]]
Output: [[0,0,0],[0,1,0],[1,2,1]]
 

Constraints:

m == mat.length
n == mat[i].length
1 <= m, n <= 104
1 <= m * n <= 104
mat[i][j] is either 0 or 1.
There is at least one 0 in mat.
 

Note: This question is the same as 1765: https://leetcode.com/problems/map-of-highest-peak/
"""

# time: O(m*n)
# space: O(m*n)

class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        dist = []
        nr , nc = len(mat), len(mat[0])
        queue = deque()
        # initalise dist to all -1
        for _ in range(nr):
            dist.append([-1] * nc)
        for r in range(nr):
            for c in range(nc):
                if mat[r][c] == 0:
                    dist[r][c] = 0
                    queue.append([r,c])
        
        while queue:
            r, c = queue.popleft()
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                r2, c2 = r + dr, c + dc
                if 0 <= r2 < nr and 0 <= c2 < nc and dist[r2][c2] == -1:
                    dist[r2][c2] = dist[r][c] + 1
                    queue.append((r2,c2))
        return dist
        
