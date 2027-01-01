class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands=0
        visit=set()
        q=collections.deque()
        rows,cols=len(grid), len(grid[0])

        def bfs(r,c):
            directions=[(1,0),(-1,0), (0,1), (0,-1)]
            visit.add((r,c))
            q.append((r,c))
            while q:
                r,c=q.popleft()
                for dr,dc in directions:
                    nr,nc = dr+r, dc+c

                    if nr in range(rows) and nc in range(cols) and (nr,nc) not in visit  and grid[nr][nc]=="1":
                        q.append((nr,nc))
                        visit.add((nr,nc)) 
 
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in visit and grid[r][c]=="1":
                    bfs(r,c)
                    islands+=1
        return islands
