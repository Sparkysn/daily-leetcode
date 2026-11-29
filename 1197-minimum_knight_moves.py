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

            

