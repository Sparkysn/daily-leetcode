"""

1197. Minimum Knight Moves
Solved
Medium

Topics
conpanies icon
Companies

Hint
In an infinite chess board with coordinates from -infinity to +infinity, you have a knight at square [0, 0].

A knight has 8 possible moves it can make, as illustrated below. Each move is two squares in a cardinal direction, then one square in an orthogonal direction.


Return the minimum number of steps needed to move the knight to the square [x, y]. It is guaranteed the answer exists.

 

Example 1:

Input: x = 2, y = 1
Output: 1
Explanation: [0, 0] → [2, 1]
Example 2:

Input: x = 5, y = 5
Output: 4
Explanation: [0, 0] → [2, 1] → [4, 2] → [3, 4] → [5, 5]
 

Constraints:

-300 <= x, y <= 300
0 <= |x| + |y| <= 300

"""

# BFS
# time: O((max(2*|x|,2*|y|))^2) due to horse able to move 2 units, then i need to cover all units that x or y is at.
# space: O((max(|x|,|y|))^2) visited set storage

class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        visited = set()
        visited.add((0,0))
        queue = deque()
        queue.append((0,0))
        moves = 0
        directions = ((-2,-1),(-2,1),(2,-1),(2,1),(-1,2),(-1,-2),(1,-2),(1,2))
        while queue:
            len_queue = len(queue)
            for _ in range(len_queue):
                current_x, current_y = queue.popleft()
                if [current_x,current_y] == [x,y]:
                    return moves
                for dx, dy in directions:
                    new_x, new_y = current_x + dx, current_y + dy
                    if -300 <= new_x <= 300 and -300 <= new_y <= 300 and (new_x,new_y) not in visited:
                        visited.add((new_x,new_y))
                        queue.append((new_x,new_y))
            moves += 1
        return -1

# bi-direction BFS (optimized)
# time: O((max(|x|,|y|))^2   # radius of now n/2 instead of n for each expansion
# space: O((max(|x|,|y|))^2) visited set storage # now double of original

class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        if (x, y) == (0, 0):
            return 0
        queue_a, queue_b = deque(), deque()
        dist_a , dist_b = {(0,0):0}, {(x,y):0}
        queue_a.append((0,0))
        queue_b.append((x,y))
        directions = ((-2,-1),(-2,1),(2,-1),(2,1),(-1,2),(-1,-2),(1,-2),(1,2))

        while queue_a and queue_b:
            # Area A (source)
            for _ in range(len(queue_a)):
                cx, cy = queue_a.popleft()
                for dx, dy in directions:
                    nxt = (cx + dx, cy + dy)
                    # touched b's area
                    if nxt in dist_b:
                        return dist_a[(cx,cy)] + 1 + dist_b[nxt]
                    if nxt not in dist_a:
                        dist_a[nxt] = dist_a[(cx,cy)] + 1
                        queue_a.append(nxt)
            # Area B (destination)
            for _ in range(len(queue_b)):
                cx, cy = queue_b.popleft()
                for dx, dy in directions:
                    nxt = (cx + dx, cy + dy)
                    # touched a's area
                    if nxt in dist_a:
                        return dist_b[(cx,cy)] + 1 + dist_a[nxt]
                    if nxt not in dist_b:
                        dist_b[nxt] = dist_b[(cx,cy)] + 1
                        queue_b.append(nxt)
        return -1
     
# time: O((max(|x|, |y|))^2)
# space: O((max(|x|, |y|))^2)
# DFS with memoization

class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        @lru_cache(maxsize=None)
        def dfs(x,y):
            # base case: (0,0)
            if x + y == 0:
                return 0
            # base case: (1,1), (0,2), (2,0)
            elif x + y == 2:
                return 2
            else:
                return min(dfs(abs(x-1),abs(y-2)), dfs(abs(x-2),abs(y-1))) + 1
        return dfs(abs(x),abs(y))
                

            
            





