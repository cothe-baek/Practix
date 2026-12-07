def solution(arr):
    from collections import deque
    answer = 0
    N = len(arr)
    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))
    clock = {
        (0, 1): (1, 0),
        (1, 0): (0, -1),
        (0, -1): (-1, 0),
        (-1, 0): (0, 1)
    }
    counter_clock = {
        (0, 1): (-1, 0),
        (-1, 0): (0, -1),
        (0, -1): (1, 0),
        (1, 0): (0, 1)
    }
    rot_map = [clock, counter_clock]
    
    def in_range(r, c):
        return 0<=r<N and 0<=c<N
    
    def movable(mode, robot):
        cnt = 0
        for r, c in robot:
            if not in_range(r, c):
                if DBG: print(mode, robot, 'not in range')
                return False
            if arr[r][c]:
                if DBG: print(mode, robot, 'colision')
                return False
            if v[mode][r][c]:
                cnt += 1
        
        if cnt == 2:
            if DBG: print(mode, robot, 'visited')
            return False
        else:
            if DBG: print(mode, robot, 'pass')
            return True
    
    def arrived(robot):
        for r, c in robot:
            if (r, c) == (N-1, N-1):
                return True
        return False

    DBG = False
    
    q = deque()
    # mode / row / col
    v = [[[0]*N for _ in range(N)] for _ in range(2)]
    
    # mode / time / robot
    q.append((0, 0, [(0, 0), (0, 1)]))
    v[0][0][0] = 1
    v[0][0][1] = 1
    
    while q:
    # for _ in range(5):
        cm, ct ,robot = q.popleft()
        if DBG: print("\ncur state:", cm, ct, robot)
        
        if arrived(robot):
            return ct
        
        nt = ct + 1
        
        # 그대로 이동
        nm = cm
        for di, dj in dirs:
            new_robot = [(ci+di, cj+dj) for ci, cj in robot]
            if not movable(nm, new_robot): continue
            
            q.append((nm, nt, new_robot))
            if DBG: print(nm, new_robot)
            for r, c in new_robot:
                v[nm][r][c] = 1
        
        # 회전 후 이동
        nm = 1^cm
        # 시계방향: 1번 중심 / 2번 중심
        for s, e in ((0, 1), (1, 0)):
            for clk in (0, 1):
                bi, bj = robot[e][0] - robot[s][0], robot[e][1] - robot[s][1]
                di, dj = rot_map[clk][(bi, bj)]
                new_robot = [(robot[s][0], robot[s][1]), (robot[s][0]+di, robot[s][1]+dj)]
                if not movable(nm, new_robot): continue
                if arr[robot[s][0]+bi+di][robot[s][1]+bj+dj]: continue
                
                q.append((nm, nt, new_robot))
                if DBG: print(nm, new_robot)
                for r, c in new_robot:
                    v[nm][r][c] = 1
        
        if DBG:
            for r in range(N):
                line = ' '.join(f'{v[0][r][c]:>2}' for c in range(N))
                line += ' |  ' + ' '.join(f'{v[1][r][c]:>2}' for c in range(N))
                print(line)
            print()
    return answer