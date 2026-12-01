class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def search(x,y):
            nonlocal seen
            if y < 0 or y > len(grid)-1: 
                return 0
            if x < 0 or x > len(grid[y])-1:
                return 0 
            if (y,x) in seen:
                return 0 
            if grid[y][x] == 0: 
                return 0 
            seen.add((y,x))
            return 1+sum([search(x+1, y), search(x-1, y), search(x, y+1), search(x, y-1)])
        seen = set()
        y = 0 
        ans = 0 
        while y < len(grid):
            x = 0 
            while x < len(grid[y]):
                if grid[y][x] == 1 and (y,x) not in seen:
                    ans = max(search(x,y), ans)
                x += 1
            y += 1 
        return ans; 