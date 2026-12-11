def solution(numbers):
    from heapq import heappop, heappush
    from collections import deque, defaultdict
    answer = 0
    N = len(numbers)
    INF = float('inf')
    dirs = ((-1, 0), (1, 0), (0, -1), (0, 1))
    dirs_diag = ((-1, -1), (-1, 1), (1, -1), (1, 1))
    
    def in_range(r, c):
        return 0<=r<4 and 0<=c<3
    
    def get_dist():
        arr = [[INF]*10 for _ in range(10)]
        numpad = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [-1, 0, -1]]
        for ci in range(4):
            for cj in range(3):
                if numpad[ci][cj] == -1:
                    continue
                a = numpad[ci][cj]
                arr[a][a] = 1
                for di, dj in dirs:
                    ni, nj = ci + di, cj + dj
                    if in_range(ni, nj) and numpad[ni][nj] != -1:
                        b = numpad[ni][nj]
                        arr[a][b] = 2
                for di, dj in dirs_diag:
                    ni, nj = ci + di, cj + dj
                    if in_range(ni, nj) and numpad[ni][nj] != -1:
                        b = numpad[ni][nj]
                        arr[a][b] = 3
        
        dist = [[INF]*10 for _ in range(10)]

        for num in range(10):
            hq = []
            heappush(hq, (0, num))
            dist[num][num] = 1

            while hq:
                ct, ci = heappop(hq)

                if ct > dist[num][ci]:
                    continue

                adj = [ni for ni in range(10) if arr[ci][ni] != INF and ci != ni]
                for ni in adj:
                    nt = ct + arr[ci][ni]
                    if nt < dist[num][ni]:
                        heappush(hq, (nt, ni))
                        dist[num][ni] = nt
        return dist
    """
    DP
    
    If the typed string is the same, less time is always better
    dp[i]: the minimum time to type the numbers[:i+1]
    
    I should consider the position of fingers, too
    Then the dp array should be
    dp[i][j][k]: the minimum time to type the first i numbers with left thumb at j and right thumb at k
    
    I also need a weight array from number to number
    dist[i][j]: time required to move from number i to j and press the button
    """

    dist = get_dist()
    
    dp = [[INF]*10 for _ in range(10)]
    dp[4][6] = 0
    
    for i, n in enumerate(numbers):
        ndp = [[INF]*10 for _ in range(10)]
        for j in range(10):
            for k in range(10):
                if dp[j][k] == INF:
                    continue
                n = int(n)
                
                if j == n:
                    ndp[n][k] = min(ndp[n][k], dp[j][k] + dist[j][n])
                    continue
                if k == n:
                    ndp[j][n] = min(ndp[j][n], dp[j][k] + dist[k][n])
                    continue
                # 왼손
                ndp[n][k] = min(ndp[n][k], dp[j][k] + dist[j][n])
                # 오른손
                ndp[j][n] = min(ndp[j][n], dp[j][k] + dist[k][n])
                
        dp = ndp
    
    # for i in range(N+1):
    #     print(i,"th dp arr for number", numbers[i-1])
    #     print(' '.join([f'{x:>2}' for x in range(-1, 10)]))
    #     for r in range(10):
    #         line = f'{r:>2} '
    #         line += ' '.join(f'{dp[i][r][c]:>2}' if dp[i][r][c]!=INF else ' .' for c in range(10))
    #         print(line)
    #     print()
    # print()
    
    answer = min(min(row) for row in dp)
    
    return answer