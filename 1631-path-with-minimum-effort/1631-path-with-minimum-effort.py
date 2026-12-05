import heapq

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        row, col = len(heights), len(heights[0])
        effort = [[float("inf")] * col for _ in range(row)]
        effort[0][0] = 0

        # Min-heap storing (current_max_effort, r, c)
        pq = [(0, 0, 0)]
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        while pq:
            dis, i, j = heapq.heappop(pq)

            # Skip stale heap entries
            if dis > effort[i][j]:
                continue

            # Guaranteed optimal the first time destination is popped from min-heap
            if i == row - 1 and j == col - 1:
                return dis

            for dx, dy in directions:
                x, y = i + dx, j + dy
                if 0 <= x < row and 0 <= y < col:
                    new_effort = max(dis, abs(heights[i][j] - heights[x][y]))
                    if new_effort < effort[x][y]:
                        effort[x][y] = new_effort
                        heapq.heappush(pq, (new_effort, x, y))

        return effort[row - 1][col - 1]