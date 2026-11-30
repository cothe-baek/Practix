def solution(user_id, banned_id):
    from collections import defaultdict
    answer = 0
    def match(uid, bid):
        return len(uid)==len(bid) and all(b=='*' or u==b for (u, b) in zip(uid, bid))
    
    cands = [[i for i, uid in enumerate(user_id) if match(uid, bid)] for bid in banned_id]
    
    lst = []
    finals = set()
    
    def dfs(n, mask):
        
        if n == len(banned_id):
            finals.add(mask)
            return
        
        for idx in cands[n]:
            if mask & 1 << idx: continue
            
            lst.append(user_id[idx])
            dfs(n+1, mask | 1 << idx)
            lst.pop()
            
    dfs(0, 0)
    
    
    return len(finals)