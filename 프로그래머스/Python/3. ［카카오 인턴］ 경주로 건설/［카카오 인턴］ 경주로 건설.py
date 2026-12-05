def solution(arr):
    from collections import deque
    N = len(arr)
    answer = 0
    dirs = ((-1, 0), (1, 0), (0, 1), (0, -1))
    def in_range(r, c):
        return 0<=r<N and 0<=c<N
    INF = float('inf')
    
    """
    It's about the minimum cost, not the shortest path.
    
    Are there any cases that the minimum cost does not come from shortest path?
    I don't think so
    
    So let's find the shortest paths first
    and then calculate the cost of each path.
    
    BFS with state (row, col, direction)
    Lower cost always beats the higher cost in a same cell
    -> use visited arrary with cost values
    
    Corner is made when cur direction and nxt direction are different
    
    Priority Queue might be the optimized answer, but let's try with queue first
    
    Edge case
        - Lower cost beats Higher cost at same cell only when those directions are same
        - so the visited array should be 3-D, same dimension to queue elements
    """

    
    q = deque()
    v = [[[INF]*4 for _ in range(N)] for _ in range(N)]
    
    for i in range(4):
        q.append((0, 0, i))
        v[0][0][i] = 0
    
    while q:
        ci, cj, cd = q.popleft()
        cur = v[ci][cj][cd]
        
        for nd, (di, dj) in enumerate(dirs):
            ni, nj = ci+di, cj+dj
            if not in_range(ni, nj) or arr[ni][nj]: continue
                
            cost = cur + 100 if nd == cd else cur + 600
            
            if cost <= v[ni][nj][nd]:
                q.append((ni, nj, nd))
                v[ni][nj][nd] = cost
        
        # print(f'after {ci, cj}')
        # for row in v:
        #     line = ' '.join(f'{'.':>3}' if row[c]==INF else f'{row[c]//100:>3}' for c in range(N))
        #     print(line)
        # print()
    
    return min(v[N-1][N-1])