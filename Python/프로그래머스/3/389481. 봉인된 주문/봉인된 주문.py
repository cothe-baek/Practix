def solution(n, bans):
    answer = ''
    def to_num(s):
        num = 0
        for c in s:
            num *= 26
            num += ord(c) - ord('a') + 1
        return num
    
    def to_spell(num):
        s = ''
        while num > 0:
            num, r = divmod(num - 1, 26)
            c = chr(97 + r)
            s += c
        return s[::-1]
    
    bans.sort(key=lambda x: (len(x), x))
    
    bans = [to_num(x) for x in bans]
    
    for num in bans:
        if num <= n:
            n += 1;
        else:
            break
    
    return to_spell(n)