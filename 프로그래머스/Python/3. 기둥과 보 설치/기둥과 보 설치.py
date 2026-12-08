def solution(N, build_frame):
    answer = set()
    
    """
    simulation
    
    follow the build_frame and check if the placement obeys the rule
    
    only check the related ones, (sr, sc) and 4 directions from it
    """
    
    arr = [[[0] * (N+1) for _ in range(N+1)] for _ in range(2)]
    type = {0:((0, 0), (1, 0)), 1:((0, 0), (0, 1))}
    struct = [[set()  for _ in range(N+1)] for _ in range(N+1)]
    
    for c, r, a, b in build_frame:
        # 설치
        if b == 1:
            if a == 0:
                if not (r == 0 or arr[1-a][r][c] or arr[a][r][c] >= 2):
                    continue
            else:
                if not ((arr[1-a][r][c]>=2 or arr[1-a][r][c+1]>=2) or (arr[a][r][c] and arr[a][r][c+1])):
                    continue
            
            
            for i, (di, dj) in enumerate(type[a]):
                ni, nj = r + di, c + dj
                arr[a][ni][nj] += i+1
                struct[ni][nj].add((c, r, a))
        
        # 제거
        else:
            chk_lst = set()
            for i, (di, dj) in enumerate(type[a]):
                ni, nj = r + di, c + dj
                arr[a][ni][nj] -= i+1
                for (cr, cc, ca) in struct[ni][nj]:
                    if (cr, cc, ca) == (c, r, a): continue
                    chk_lst.add((cr, cc, ca))
                    
            removable = True
            for cc, cr, ca in chk_lst:
                if ca == 0:
                    if not (cr == 0 or arr[1-ca][cr][cc] or arr[ca][cr][cc] >= 2):
                        removable = False
                        break
                else:
                    if not ((arr[1-ca][cr][cc]>=2 or arr[1-ca][cr][cc+1]>=2) or (arr[ca][cr][cc]==3 and arr[ca][cr][cc+1]==3)):
                        removable = False
                        break
            
            if removable:
                for i, (di, dj) in enumerate(type[a]):
                    ni, nj = r + di, c + dj
                    struct[ni][nj].remove((c, r, a))
            else:
                for i, (di, dj) in enumerate(type[a]):
                    ni, nj = r + di, c + dj
                    arr[a][ni][nj] += i+1
            
    for i in range(N+1):
        for j in range(N+1):
            for (c, r, a) in struct[i][j]:
                answer.add((c, r, a))
    
    answer = list(answer)
    answer.sort()
    
    return answer