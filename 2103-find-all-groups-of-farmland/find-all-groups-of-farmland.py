class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        res = []
        ROWS,COLS = len(land),len(land[0])
        visited = [[False]*COLS for _ in range(ROWS)]
        dirs = [
            (1,0),
            (-1,0),
            (0,1),
            (0,-1)
        ]
        for r in range(ROWS):
            for c in range(COLS):
                if land[r][c] == 0: visited[r][c] = True
        for r in range(ROWS):
            for c in range(COLS):
                if land[r][c] == 1 and not visited[r][c]:
                    mR,mC,mxR,mxC = r,c,r,c
                    visited[r][c] = True
                    q = deque([])
                    q.append((r,c))
                    while q:
                        R,C = q.popleft()
                        if R<=mR and C<=mC:
                            mR,mC = R,C
                        if R>=mxR and mxC<=C:
                            mxR,mxC = R,C
                        for x,y in dirs:
                            nx,ny = R+x, C+y
                            if nx<0 or nx>=ROWS or ny<0 or ny>=COLS: continue
                            if visited[nx][ny]: continue
                            visited[nx][ny] = True
                            q.append((nx,ny))

                    res.append([mR,mC,mxR,mxC])
        return res