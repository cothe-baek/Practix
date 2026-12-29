def solution(arr, commands):
    from collections import defaultdict
    
    DBG = False
    def myp(title):
        if not DBG: return
        if title: print(title)
        print(apps)
        answer = [[0]*M for _ in range(N)]
        for n, [si, sj, k] in apps.items():
            for i in range(si, si + k):
                for j in range(sj, sj + k):
                    answer[i][j] = n

        for row in answer:
            for val in row:
                print(f'{val:>2}' if val else ' .', end=' ')
            print()
        print()
    
    def checkRange(si, sj, k):
        wrapped = True
        if not (si + k - 1 < N):
            si = 0
        elif not (si >= 0):
            si = N - k
        elif not (sj + k - 1 < M):
            sj = 0
        elif not (sj >= 0):
            sj = M - k
        else:
            wrapped = False
            
        return si, sj, wrapped
    
    def overlap(n, o):
        si, sj, k = apps[n]
        oi, oj, ok = apps[o]
        nPos = set()
        
        for i in range(si, si + k):
            for j in range(sj, sj + k):
                nPos.add((i, j))
        
        for i in range(oi, oi + ok):
            for j in range(oj, oj + ok):
                if (i, j) in nPos:
                    return True
        
        return False
    
    answer = [[]]
    N, M = len(arr), len(arr[0])
    dirs = ((0, 0), (0, 1), (1, 0), (0, -1), (-1, 0))
    K = 0
    
    apps = {}
    for i in range(N):
        for j in range(M):
            if arr[i][j]:
                if arr[i][j] not in apps:
                    apps[arr[i][j]] = [i, j, 1]
                    K = max(K, arr[i][j])
                else:
                    apps[arr[i][j]][2] = i - apps[arr[i][j]][0] + 1
    
    
    myp('start')
    
    for num, d in commands:
        
        pushed = defaultdict(set)
        pushed[num].add(-1)
        
        while pushed:
            # print(len(pushed), sorted(set(pushed)))
            newPushed = defaultdict(set)
            wrapped = [False] * (K+1)
            
            for n, pusher in pushed.items():
                # if pusher != -1 and not overlap(n, pusher):
                #     continue
                ci, cj, k = apps[n]
                di, dj = dirs[d]
                si, sj = ci + di, cj + dj
                # range check
                si, sj, wrap = checkRange(si, sj, k)
                apps[n] = [si, sj, k]
                if wrap: wrapped[n] = True
                
            
            for n, pusher in pushed.items():
            
                for o, [oi, oj, _] in apps.items():
                    if o == n: continue

                    if overlap(n, o):
                        if o in newPushed.get(n, ()):
                            continue
                        if wrapped[n] and wrapped[o]:
                            if o in pusher:
                                newPushed[n].add(o)
                            else:
                                newPushed[o].add(n)
                        elif wrapped[n]:
                            newPushed[o].add(n)
                        elif wrapped[o]:
                            newPushed[n].add(o)
                        elif o in pusher:
                            newPushed[n].add(o)
                        else:
                            newPushed[o].add(n)
            
            pushed = newPushed
            
        myp(f'cmd: {num, d}')
    
    answer = [[0]*M for _ in range(N)]
    for n, [si, sj, k] in apps.items():
        for i in range(si, si + k):
            for j in range(sj, sj + k):
                answer[i][j] = n
        
    return answer