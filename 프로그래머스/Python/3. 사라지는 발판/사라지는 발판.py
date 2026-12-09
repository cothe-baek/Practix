def solution(arr, aloc, bloc):
    answer = -1
    N, M = len(arr), len(arr[0])
    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))
    
    """
    - A player can only move to an adjacent cell (up, down, left, right) that has a tile.
    - When a player moves, the tile they were standing on disappears.

    - If none of the four adjacent cells has a tile, the player can't move and loses.
    - If both players are on the same cell and one moves away, the tile disappears
      and the other player loses.

    - Player A always moves first.
    - Both players play optimally:
      - A player who can win tries to win in as few moves as possible.
      - A player who is bound to lose tries to last as many moves as possible.

    How can I determine which player can win?
    """
    def in_range(r, c):
        return 0<=r<N and 0<=c<M
    
    def judge(board, players, turn, cnt=None):
        ci, cj = players[turn][0], players[turn][1]
        oi, oj = players[turn^1][0], players[turn^1][1]
        win_cnts = []
        lose_cnts = []
        
        if not board[ci][cj]:
            return "lose", 0
        
        for di, dj in dirs:
            ni, nj = ci+di, cj+dj
            
            if in_range(ni, nj) and board[ni][nj]:
                new_board = [row[:] for row in board]
                new_board[ci][cj] = 0
                
                new_players = [(-1, -1) for _ in range(2)]
                new_players[turn] = (ni, nj)
                new_players[turn^1] = (oi, oj)
                
                result, rcnt = judge(new_board, new_players, turn^1, cnt)
                if result == "lose":
                    win_cnts.append(rcnt)
                else:
                    lose_cnts.append(rcnt)
                    
        if not win_cnts and not lose_cnts:
            return "lose", 0
            
        # no win -> lose
        if not win_cnts:
            return "lose", max(lose_cnts) + 1
        # at least one win -> do it
        else:
            win_cnts.sort()
            return "can_win", min(win_cnts) + 1
    
    _, answer = judge(arr, (aloc, bloc), 0)

    return answer