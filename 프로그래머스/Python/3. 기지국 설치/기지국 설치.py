def solution(N, stations, W):
    answer = 0
    DBG = False

    """
    Transfer the electric wave to every APTs with minimum additional stations
    
    Category: Paramtric search
    
    [can_transfer Judging]
    N <= 200 million  ->  Time over
    1. E stations * (2W+1) < N  ->  False
    2. If >=, it's possible but static stations (rhyme) makes edge cases
        - define static EMPTY ranges with static stations
        - going over stations, [prev, i - W - 1] is the empty range, i + W + 1 becomes prev
        - but, if i - W - 1 < prev, range is not made, and only i + W + 1 becomes prev
    3. if empty ranges are defined, fill the ranges with rules
        - to fill the range [a, b]
        - required # stations to fill the range is defined by
        - b - a + 1 // (2W + 1)
        - there's no probability which the placed station's coverage overflows to the next empty range
    4. If additional # stations <= Parameter k, done.
    """

    def can_transfer():
        
        cnt = 0
        for a, b in empty_regions:
            cnt += (b - a + 1 + 2*W) // (2*W + 1)
            if DBG: print((b - a + 1 + 2*W) // (2*W + 1), 'stations are required to fill', a, b)
        
        return cnt

    def get_empty_regions():
        lst = []
        prev = 1
        cnt = 0
        for i in stations:
            if i - W - 1 < prev:
                prev = i + W + 1
                continue
            lst.append((prev, i - W - 1))
            cnt += i - W - prev
            prev = i + W + 1
        
        if prev <= N:
            lst.append((prev, N))
            cnt += N - prev + 1
        
        return lst, cnt
                
    empty_regions, empty_len = get_empty_regions()
    if DBG: print(empty_regions, empty_len)
    
    required = can_transfer()
    left, right = 0, N
    
    while left < right:
        mid = (left + right) // 2
        
        if mid >= required:
            right = mid
        else:
            left = mid + 1
            
    answer = left
    
    return answer