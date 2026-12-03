def solution(dice):
    from collections import defaultdict
    answer = []
    N = len(dice)
    K = N // 2
    """
    주사위 N개, 1 ~ N까지 번호
    A랑 B가 반으로 나눠서 가져감
    
    점수 큰 쪽이 승리, 같으면 무승부
    A가 승리할 확률이 높아지도록 주사위 가져가려 함
    A가 골라야 하는 주사위 번호를 오름차순으로 반환

    [풀이]
    1. 모든 나누는 조합 구하기
    2. 조합마다, A와 B의 출력 분포 구하기 (dp)
        - 최댓값 500 -> 길이 501 배열 사용
    3. B는 prefix sum으로 미리 특정값 이하 경우의 수 구해놓고
    4. A랑 B 투 포인터 돌려서 A 승 개수 세기
    5. 모든 조합에서 어떻게 되는지 보고 가져갈 주사위 선택
    """
    def get_combinations():
        lst = []
        A = [0]
        B = []
        v = set([0])

        def dfs(n):
            if len(A) == K:
                B = [x for x in range(N) if x not in v]
                lst.append((tuple(A), tuple(B)))
                return

            for i in range(n, N):
                A.append(i)
                v.add(i)
                dfs(i+1)
                A.pop()
                v.remove(i)

        # A 하나를 처음걸로 고정하고 돌리면, 딱 반만 탐색 가능
        # 왜그런지 수학적으로 설명 못하겠음. 설명부탁
        dfs(1)
    
        return lst
    
    AB_lst = get_combinations()
    
    def get_dp(comb):
        dp = {}
        dp[0] = 1
        
        for idx in comb:
            ndp = {}
            for k, v in dp.items():
                for n in dice[idx]:
                    nk = k + n
                    if nk in ndp:
                        ndp[nk] += v
                    else:
                        ndp[nk] = v
            dp = ndp
        
        lst = [0] * 501
        mx = 0
        for k, v in dp.items():
            lst[k] = v
            mx = max(mx, k)
            
        return lst, mx+1
        
    wins = []
    print(len(AB_lst))
    for comb_idx, (A, B) in enumerate(AB_lst):
        Aout, mx_a = get_dp(A)
        Bout, mx_b = get_dp(B)
        
        prefix_B = [0] * 501
        presum = 0
        
        for i, cnt in enumerate(Bout):
            presum += cnt
            prefix_B[i] = presum
            
        win = 0
        lose = 0
        for a in range(501):
            if Aout[a] == 0: continue
            # print(a, prefix_B[a-1])
            win += Aout[a] * prefix_B[a-1]
            if mx_b > a:
                lose += Aout[a] * (prefix_B[mx_b] - prefix_B[a])
                
        wins.append((win, A))
        wins.append((lose, B))
        
    
    win, indices = max(wins)
    
    answer = [x+1 for x in indices]
    return answer