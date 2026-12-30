def solution(N, cores):
    
    """
    First task starts at time 0
    
    Find the minimum time that every task are started
    
    Get the number of started tasks for each cpu by dividing time by cpu's processing time
    ex) core = 3
        0 -> 1
        1 -> 1
        2 -> 1
        3 -> 2
        ...
        6 -> 3
    """
    def numTaskStarted(t):
        cnt = 0
        for core in cores:
            cnt += 1 + t // core
        
        return cnt
    
    
    left, right = 0, 5 * 10**8
    while left < right:
        mid = (left + right) // 2
        
        if numTaskStarted(mid) >= N:
            right = mid
        else:
            left = mid + 1
    
    remainingTasks = N - numTaskStarted(left-1)
    onCPUs = [(i, x) for i, x in enumerate(cores, 1) if left % x == 0]
    
    # print(remainingTasks)
    # print(onCPUs)
    answer = onCPUs[remainingTasks-1][0]
    
    return answer