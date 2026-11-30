def solve(n, k):
    import math
    
    answer = 0
    
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, math.isqrt(n)+1):
            if n % i == 0:
                return False
        return True
    
    def to_base(n, k):
        digits = []
        
        while n > 0:
            n, r = divmod(n, k)
            digits.append(str(r))
        
        return ''.join(reversed(digits))
    
    num = to_base(n, k)
    lst = num.split('0')
    
    for x in lst:
        if not x: continue
        
        if is_prime(int(x)):
            answer += 1
    
    return answer

def solution(*args):
    import traceback
    
    try:
        return solve(*args)
    except Exception:
        return traceback.format_exc(limit=100)