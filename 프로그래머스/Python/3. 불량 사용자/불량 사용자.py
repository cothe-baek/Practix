def solution(user_id, banned_id):
    from collections import defaultdict, Counter
    answer = 0
    
    cands = defaultdict(set)
    cnts = Counter(banned_id)
    
    for bid in banned_id:
        for uid in user_id:
            if len(bid) != len(uid): continue
            
            for i in range(len(bid)):
                if bid[i] != '*' and bid[i] != uid[i]:
                    break
            else:
                cands[bid].add(uid)
    
    # print(cands)
    if not cands:
        return 0
    
    lst = []
    v = set()
    finals = set()
    def dfs(n):
        
        if len(v) == len(banned_id):
            cand = tuple(sorted(list(v)))
            if cand not in finals:
                finals.add(cand)
            return
        
        for uid in cands[banned_id[n]]:
            if uid in v: continue
            v.add(uid)
            lst.append(uid)
            dfs(n+1)
            v.remove(uid)
            lst.pop()
            
    dfs(0)
    
    
    return len(finals)