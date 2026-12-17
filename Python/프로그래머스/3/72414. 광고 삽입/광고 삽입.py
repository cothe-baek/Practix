def solution(play_time, adv_time, logs):
    answer = ''
    def time_to_scalar(time_str):
        h, m, s = map(int, time_str.split(":"))
        return h * 3600 + m * 60 + s
    
    def scalar_to_time(time):
        h = '0' + str(time // 3600)
        m = '0' + str(time % 3600 // 60)
        s = '0' + str(time % 60)
        return h[-2:] + ':' + m[-2:] + ':' + s[-2:]
    
    play_time = time_to_scalar(play_time)
    adv_time = time_to_scalar(adv_time)
    starts = []
    ends = []
    for log in logs:
        a, b = log.split('-')
        a, b = time_to_scalar(a), time_to_scalar(b)
        starts.append(a)
        ends.append(b)
    
    """
    Maximize the playtime of users watching ad
    
    Sliding Window Problem
    
    set two lists, starts and ends, each denotes the oreumchasun of starting and ending point of playtimes
    Initialize: start from the starts[0], cnt +1 if cur meets the starting points, cnt -1 if cur meets the ending points
    At the moment when the window range [a, b] is initialized, move a and b at the same time with same logic
    at every movement of a, the watching ad time decreases, where b movement increases the watching time with a value of cnt
    
    """
    starts.sort()
    ends.sort()
    asi, aei = 0, 0
    bsi, bei = 0, 0
    acnt, bcnt = 0, 0
    tmp = 0
    
    # Initailize the window
    for b in range(adv_time + 1):
        while bsi < len(starts) and b > starts[bsi]:
            bsi += 1
            bcnt += 1
        while bei < len(ends) and b > ends[bei]:
            bei += 1
            bcnt -= 1
        
        tmp += bcnt
    
    mx_time, mx_pos = tmp, 0
    a, b = 0, adv_time
    
    print(mx_time)
    while b <= play_time:
        a += 1
        b += 1
        
        while asi < len(starts) and a > starts[asi]:
            asi += 1
            acnt += 1
        while aei < len(ends) and a > ends[aei]:
            aei += 1
            acnt -= 1
        
        while bsi < len(starts) and b > starts[bsi]:
            bsi += 1
            bcnt += 1
        while bei < len(ends) and b > ends[bei]:
            bei += 1
            bcnt -= 1
        
        tmp += bcnt
        tmp -= acnt
        
        if tmp > mx_time:
            mx_time = tmp
            mx_pos = a
        
    return scalar_to_time(mx_pos)