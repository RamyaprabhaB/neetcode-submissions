class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
       
       islands=0
       row,col=len(grid), len(grid[0])
       visit=set()
       q=collections.deque()

       def bfs(r,c):
        q.append((r,c))
        while q:
            r,c=q.popleft()
            directions=[(1,0),(-1,0), (0,1),(0,-1)]
            for dr,dc in directions:
                rows=dr+r
                cols=dc+c
                if rows in range(row) and cols in range(col) and(rows,cols) not in visit and grid[rows][cols]=="1":
                    visit.add((rows,cols))
                    q.append((rows,cols))              
            
       for r in range(row):
            for c in range(col):
                if (r,c) not in visit and grid[r][c]=="1":
                    bfs(r,c)
                    islands+=1
       return islands