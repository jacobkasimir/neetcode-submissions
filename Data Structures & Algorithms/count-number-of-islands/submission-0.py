from collections import deque
from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
            
        rows, cols = len(grid), len(grid[0])
        visited = set()
        islands = 0

        def bfs(r, c):
            q = deque([(r, c)])
            visited.add((r, c))
            
            while q:
                x, y = q.popleft()
                # Alle 4 Nachbarn prüfen (unten, oben, rechts, links)
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nx, ny = x + dx, y + dy
                    if (0 <= nx < rows and 0 <= ny < cols and 
                        grid[nx][ny] == "1" and (nx, ny) not in visited):
                        q.append((nx, ny))
                        visited.add((nx, ny))

        # Gesamtes Grid absuchen
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    islands += 1
                    bfs(r, c)
                    
        return islands