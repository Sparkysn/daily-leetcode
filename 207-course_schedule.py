"""

207. Course Schedule
Solved
Medium

Topics
conpanies icon
Companies

Hint
There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.

For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
Return true if you can finish all courses. Otherwise, return false.

 

Example 1:

Input: numCourses = 2, prerequisites = [[1,0]]
Output: true
Explanation: There are a total of 2 courses to take. 
To take course 1 you should have finished course 0. So it is possible.
Example 2:

Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
Output: false
Explanation: There are a total of 2 courses to take. 
To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.
 

Constraints:

1 <= numCourses <= 2000
0 <= prerequisites.length <= 5000
prerequisites[i].length == 2
0 <= ai, bi < numCourses
All the pairs prerequisites[i] are unique.

"""

# time: O(m+n)
# space: O(m+n)
# kahn algo

from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for a,b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1

        queue = deque()
        taken = 0

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        
        while queue:
            node = queue.popleft()
            taken += 1
            for nxt in adj[node]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)
        
        return taken == numCourses

# time: O(n+m)
# space: O(n+m)
# DFS

from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        for a,b in prerequisites:
            adj[b].append(a)

        # 0 = unvisited, 1 = on the current path, 2 = finished
        state = [0] * numCourses

        def has_cycle(c:int)->bool:
            # cycle detected
            if state[c] == 1:
                return True
            # fully explored
            if state[c] == 2:
                return False
            # mark enter
            state[c] = 1
            for nxt in adj[c]:
                if has_cycle(nxt):
                    return True
            # mark finish
            state[c] = 2
            return False

        for c in range(numCourses):
            if has_cycle(c):
                return False
        return True






