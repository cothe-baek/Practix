def solution(N, M, x, y, r, c, k):
    import sys
    sys.setrecursionlimit(10**6)
    
    answer = ''
    dirs = {'d': (1, 0), 'l': (0, -1), 'r': (0, 1), 'u': (-1, 0)}
    
    def in_range(r, c):
        return 0<=r<N and 0<=c<M
    
    """
    Dicionary order means d -> l -> r -> u
    
    Loop can be created by doing opposite directions or all 4 directions in in series
    Each require 2 or 4 movements
    Then the problem converges to
        1. count every minimum movement to reach the destination
        2. See if k can be made by adding even number (movements required to make the loop)
        3. if not, return "impossible"
        4. if can, sort the movements by rules
        but how could i build the rules? there are so many edge cases related to out-of-range movements
    
    Maybe I shoud get the minimum distance route (fastest dictionary order) with bfs?
    """
    
    x, y, r, c = x-1, y-1, r-1, c-1
    
    def possible(x, y, r, c, k):
        
        row_move = r - x
        col_move = c - y

        rem = k - (abs(row_move) + abs(col_move))
    
        if rem < 0 or rem % 2 != 0:
            return False
        else:
            return True
        
    if not possible(x, y, r, c, k):
        return "impossible"
    
    found = False
    lst = []
    def dfs(ci, cj, ck):
        nonlocal answer, found
        
        if found or not in_range(ci, cj) or not possible(ci, cj, r, c, ck):
            return
        
        if (ci, cj) == (r, c) and ck == 0:
            answer = ''.join(lst)
            found = True
            return
        
        for key, v in dirs.items():
            di, dj = v
            ni, nj, nk = ci+di, cj+dj, ck-1
            
            lst.append(key)
            dfs(ni, nj, nk)
            lst.pop()
            
    dfs(x, y, k)
    
    return answer