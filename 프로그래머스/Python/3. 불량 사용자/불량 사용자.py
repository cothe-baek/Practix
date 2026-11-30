def solution(user_id, banned_id):
    from collections import defaultdict
    answer = 0
    
    cands = defaultdict(set)
    uid2idx = {}
    for idx, uid in enumerate(user_id):
        uid2idx[uid] = idx
    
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
    finals = set()
    
    def dfs(n, mask):
        
        if mask.bit_count() == len(banned_id):
            if mask not in finals:
                finals.add(mask)
            return
        
        for uid in cands[banned_id[n]]:
            idx = uid2idx[uid]
            if mask & 1 << idx: continue
            
            lst.append(uid)
            dfs(n+1, mask | 1 << idx)
            lst.pop()
            
    dfs(0, 0)
    
    
    return len(finals)