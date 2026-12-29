def solution(routes):
    
    """
    Placing camera at the end of each car's route is ALWAYS good
    """
    routes.sort(key=lambda x: x[1])
    
    cnt = 0
    pos = -30001
    for a, b in routes:
        if not (a <= pos <= b):
            pos = b
            cnt += 1
    
    
    return cnt