def solution(N, path, order):
    from collections import deque, defaultdict
    answer = True
    """
    n개의 방이 있는 동굴 0idx
    양방향 간선
    중복 간선 없음
    임의의 두 방 사이 최단 경로도 유일함
    이동 불가능한 경우 없음
    
    1. 모든 방 최소 한번씩 방문
    2. 특정 방은 선행 방문해야 하는 '다른' 방이 존재함 (없거나 1개)
        - 연속해서 방문할 필요는 없음
    
    규칙에 맞게 탐험이 가능한지 찾기
    
    안되는 3번 예제를 보니까 4 -> 1 이랑 8 -> 7 이 둘이 충돌함
    4를 가려면 7을 거쳐야 하고 8을 가려면 1을 거쳐야 하고
    이걸 어떻게 표현해서 거를 수 있을까
    
    주어진 path 자체는 방향을 내포하지 않으니
    0에서 출발해서 bfs를 하면, 모든 이동 사례(?)들을 수집할 수 있고
    그 이동 사례들 중 1->8 / 7->4가 있을텐데
    4->1 이랑 8->7을 만족하려면
    """
    edges = defaultdict(list)
    for a, b in path:
        edges[a].append(b)
        edges[b].append(a)
    
    route = defaultdict(list)
    
    for a, b in order:
        route[a].append(b)
    
    q = deque()
    v = [0] * N
    q.append(0)
    v[0] = 1
    while q:
        ci = q.popleft()
        
        for ni in edges[ci]:
            if v[ni]: continue
            q.append(ni)
            v[ni] = 1
            route[ci].append(ni)
    
    # node, in/out
    stack = [(0, 0)]
    v = set()
    visited = set()
    conflict = False
    while stack and not conflict:
        cur, out = stack.pop()
        if not out:
            v.add(cur)
            stack.append((cur, 1))
            for nxt in route[cur]:
                if nxt in v:
                    conflict = True
                    break
                if nxt in visited:
                    continue
                stack.append((nxt, 0))
        else:
            visited.add(cur)
            v.remove(cur)
        
    answer = not conflict
    
    return answer