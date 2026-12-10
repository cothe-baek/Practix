def solution(n, cores):

    def last_work_started_at(t):
        nonlocal n
        
        cnt = 0
        for core in cores:
            cnt += (t+1 + core-1) // core
            
        if cnt >= n:
            return True
        return False
            
    left, right = 0, 10**9
    
    while left < right:
        mid = (left + right) // 2
        
        if last_work_started_at(mid):
            right = mid
        else:
            left = mid + 1
    
    prev = left - 1
    cur = left
    
    cnt = 0
    for core in cores:
        cnt += (prev+1 + core-1) // core
    
    n -= cnt + 1
    lst = [i+1 for i, x in enumerate(cores) if cur % x == 0]
    answer = lst[n]
    
    return answer