from collections import defaultdict, Counter
DBG = False

def solution(gems):
    answer = []
    
    """
    Two pointer
    """

    from collections import defaultdict

    gemCnts = defaultdict(int)
    for gem in gems:
        gemCnts[gem] += 1
    
    N = len(gemCnts)
    
    best_a, best_b = 0, len(gems)
    curGems = defaultdict(int)
    b = 0
    curGems[gems[0]] += 1
    
    for a in range(len(gems)):
        if a > 0:
            if curGems[gems[a-1]] == 1:
                del curGems[gems[a-1]]
            else:
                curGems[gems[a-1]] -= 1
        
        while len(curGems) < N and b < len(gems) - 1:
            b += 1
            curGems[gems[b]] += 1
        
        if len(curGems) == N and b - a < best_b - best_a:
            best_a, best_b = a, b
    
    answer = [best_a + 1, best_b + 1]
        
    return answer