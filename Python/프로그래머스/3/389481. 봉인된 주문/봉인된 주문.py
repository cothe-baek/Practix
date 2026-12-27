def solution(n, bans):
    answer = ''
    
    def toNum(s):
        num = 0
        for c in s:
            num *= 26
            num += ord(c) - ord('a') + 1

        return num
    
    def toSpell(num):
        s = []
        while num > 0:
            num, r = divmod(num - 1, 26)
            s.append(chr(r + 97))
            
        return ''.join(s[::-1])
    
    bans = [toNum(s) for s in bans]
    bans.sort()
    
    for num in bans:
        if num <= n:
            n += 1
    
    return toSpell(n)