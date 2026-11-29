def solution(sticker):
    answer = 0
    N = len(sticker)

    """
    합이 최대가 되게 스티커 뜯기
    
    첫 스티커 뜯은 상태, 못뜯는 상태 두가지에서 각각 dp 하기
    dp[i][j] = i번째 스티커까지 봤을 때 최대 점수 j: 0뜯 1안뜯
    """
    
    # 첫 스티커 뜯음 (마지막 불가능)
    dp = [[0] * 2 for _ in range(N)]
    dp[0][0] = sticker[0]
    
    for i in range(1, N):
        # 뜯기 (이전꺼 안뜯긴 경우에만)
        if i < N-1:
            dp[i][0] = max(dp[i][0], dp[i-1][1] + sticker[i])
        # 안뜯기
        dp[i][1] = max(dp[i][1], dp[i-1][0], dp[i-1][1])
    
    answer = max(dp[-1])
    
    # 첫 스티커 안뜯음 (마지막 가능)
    dp = [[0] * 2 for _ in range(N)]
    
    for i in range(1, N):
        # 뜯기 (이전꺼 안뜯긴 경우에만)
        dp[i][0] = max(dp[i][0], dp[i-1][1] + sticker[i])
        
        # 안뜯기
        dp[i][1] = max(dp[i][1], dp[i-1][0], dp[i-1][1])
    
    answer = max(answer, max(dp[-1]))
    
    return answer