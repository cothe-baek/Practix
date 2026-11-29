def solution(n, works):
    from heapq import heappush, heappop
    answer = 0
    
    """
    야근 피로도: 남은 일의 작업량 제곱합
    N시간 동안 야근 피로도를 최소화하기
    
    제곱합이면 그냥 큰거부터 하면 되는 거 아닌가
    Priority Queue 문제구나
    """
    hq = []
    
    for work in works:
        heappush(hq, -work)
    
    for _ in range(n):
        q = heappop(hq)
        if q == 0: break
        
        heappush(hq, q+1)
    
    answer = sum([x**2 for x in hq])
    
    return answer