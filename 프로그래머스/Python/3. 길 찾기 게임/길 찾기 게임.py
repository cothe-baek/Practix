def solution(nodeinfo):
    import sys
    sys.setrecursionlimit(10 ** 6)
    N = len(nodeinfo)
    class Node:
        def __init__(self, idx, x, y):
            self.idx = idx
            self.x = x
            self.y = y
            self.left = None
            self.right = None
        
        def __repr__(self):
            return f'{self.idx, self.x, self.y}'
            
    answer = []
    
    nodes = [(idx+1, x[0], x[1]) for idx, x in enumerate(nodeinfo)]
    nodes.sort(key=lambda x: (-x[2], x[1]))
    root = None
    
    node = [None for _ in range(N+1)]
    for idx, x, y in nodes:
        node[idx] = Node(idx, x, y)
        if root is None:
            root = node[idx]
        else:
            cur = root
            while True:
                if node[idx].x < cur.x:
                    if cur.left is None:
                        cur.left = node[idx]
                        break
                    else:
                        cur = cur.left
                else:
                    if cur.right is None:
                        cur.right = node[idx]
                        break
                    else:
                        cur = cur.right
    
    pre = []
    post = []
    def dfs(n):
        pre.append(n)
        for nxt in (node[n].left, node[n].right):
            if nxt is None:
                continue
            dfs(nxt.idx)
        post.append(n)
    
    dfs(root.idx)
    answer.append(pre)
    answer.append(post)
    return answer