def solution(user_id, banned_id):
    
    """
    Find possible ids for each banned_ids
    Make combinations of them
    """
    def same(a, b):
        if a == '*' or b == '*' or a == b:
            return True
        return False
    
    def align(bid, uid):
        if len(bid) != len(uid):
            return False
        return all(same(a, b) for a, b in zip(bid, uid))
    
    aligns = {bid:[uid for uid in user_id if align(bid, uid)] for bid in banned_id}
    
    toIdx = {uid: i for i, uid in enumerate(user_id)}
    v = 0
    ans = set()
    
    def dfs(n):
        nonlocal v
        
        if n == len(banned_id):
            ans.add(v)
            return
        
        for uid in aligns[banned_id[n]]:
            if v & 1 << toIdx[uid]: continue
            v |= 1 << toIdx[uid]
            dfs(n+1)
            v &= ~(1 << toIdx[uid])
    
    dfs(0)
    
    return len(ans)