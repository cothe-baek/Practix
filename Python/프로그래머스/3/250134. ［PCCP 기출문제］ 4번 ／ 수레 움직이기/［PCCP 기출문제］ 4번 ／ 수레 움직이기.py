def solution(maze):
    answer = float('inf')
    N, M = len(maze), len(maze[0])
    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))
    
    red_v = [[0]*M for _ in range(N)]
    blue_v = [[0]*M for _ in range(N)]
    
    for i in range(N):
        for j in range(M):
            if maze[i][j] == 1:
                rsi, rsj = i, j
            elif maze[i][j] == 2:
                bsi, bsj = i, j
            elif maze[i][j] == 3:
                rei, rej = i, j
            elif maze[i][j] == 4:
                bei, bej = i, j
    
    def in_range(r, c):
        return 0<=r<N and 0<=c<M
        
    def dfs(ri, rj, bi, bj, turn):
        nonlocal answer
        if turn == answer:
            return
        
        if (ri, rj) == (rei, rej) and (bi, bj) == (bei, bej):
            if turn < answer:
                answer = turn
            return
        
        # 가능한 다음 위치들 구하기
        reds, blues = [], []
        for di, dj in dirs:
            if (ri, rj) != (rei, rej):
                rni, rnj = ri + di, rj + dj
                if in_range(rni, rnj) and not red_v[rni][rnj] and maze[rni][rnj] != 5:
                    reds.append((rni, rnj))
            else:
                reds.append((ri, rj))
            
            if (bi, bj) != (bei, bej):
                bni, bnj = bi + di, bj + dj
                if in_range(bni, bnj) and not blue_v[bni][bnj] and maze[bni][bnj] != 5:
                    blues.append((bni, bnj))
            else:
                blues.append((bi, bj))
        
        nxt_states = []
        for red_nxt in reds:
            for blue_nxt in blues:
                if red_nxt == blue_nxt: continue
                if red_nxt == (bi, bj) and blue_nxt == (ri, rj): continue
                nxt_states.append((red_nxt, blue_nxt))
        
        for (rni, rnj), (bni, bnj) in nxt_states:
            red_v[rni][rnj] = 1
            blue_v[bni][bnj] = 1
            dfs(rni, rnj, bni, bnj, turn + 1)
            red_v[rni][rnj] = 0
            blue_v[bni][bnj] = 0
    
    red_v[rsi][rsj] = 1
    blue_v[bsi][bsj] = 1
    dfs(rsi, rsj, bsi, bsj, 0)
    
    if answer == float('inf'):
        return 0
    else:
        return answer