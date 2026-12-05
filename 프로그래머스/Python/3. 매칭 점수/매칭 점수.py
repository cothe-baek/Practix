def solution(query, pages):
    answer = 0
    DBG = False
    
    query = query.lower()
    
    info = {}
    for idx, page in enumerate(pages):
        # url
        start = page.find('<meta property="og:url" content="') + len('<meta property="og:url" content="')
        end = page.find('"', start)
        url = page[start:end]
        if DBG: print('url:', url)
        
        # body
        start = page.find('<body>') + len('<body>')
        end = page.find('</body>', start)
        body = page[start:end]
        
        # words and hyperlinks
        words, wtmp = [], []
        cands, ltmp = [], []
        s = False
        i = 0
        while i < len(body):
            c = body[i].lower()
            if c == '<':
                while c != '>':
                    c = body[i]
                    ltmp.append(c)
                    i += 1
                cands.append(''.join(ltmp))
                ltmp = []
                if wtmp:
                    words.append(''.join(wtmp))
                    wtmp = []
                    
            else:
                if 'a' <= c <= 'z':
                    wtmp.append(c)
                elif wtmp:
                    words.append(''.join(wtmp))
                    wtmp = []
                i += 1

        if wtmp:
            words.append(''.join(wtmp))
            wtmp = []
            
        base = 0
        for word in words:
            if word.lower() == query:
                base += 1
        
        links = []
        for link in cands:
            start = link.find('<a href="')
            if start == -1:
                continue
            start += len('<a href="')
            end = link.find('"', start)
            links.append(link[start:end])
            
        if DBG:
            print('body:', body)
            print('words:', words)
            print('links:', links)
            print()
        
        info[url] = {}
        info[url]['idx'] = idx
        info[url][url] = url
        info[url]['base_score'] = base
        info[url]['words'] = words
        info[url]['links'] = links
        info[url]['ex_score'] = len(links)
    
    for page in info.values():
        page['link_score'] = 0

    for src, tmp in info.items():
        for link in tmp['links']:
            if link == src:
                continue
            if link in info:
                info[link]['link_score'] += tmp['base_score'] / tmp['ex_score']

    lst = []
    for url, page in info.items():
        page['matching_score'] = page['base_score'] + page['link_score']
        lst.append((-page['matching_score'], page['idx']))

    answer = min(lst)[1]
    
    return answer