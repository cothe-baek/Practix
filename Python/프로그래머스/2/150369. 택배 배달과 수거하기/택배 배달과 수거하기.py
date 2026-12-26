def solution(cap, N, deliveries, pickups):
    answer = 0
    dcap, pcap = 0, 0
    dcnt, pcnt = 0, 0
    full = False
    DBG = False
    dpoints = []
    ppoints = []
    
    i = N-1
    while i >= 0:
        if deliveries[i] == 0:
            i -= 1
            continue
        
        if dcap < deliveries[i]:
            if DBG: print('delivery at', i+1, 'ran out, reset')
            deliveries[i] -= dcap
            dcap = cap
            dpoints.append(i+1)
        else:
            if DBG: print('delivery at', i+1, 'succeed')
            dcap -= deliveries[i]
            deliveries[i] = 0
            i -= 1
        
    
    i = N-1
    while i >= 0:
        if pickups[i] == 0:
            i -= 1
            continue
        
        if pcap < pickups[i]:
            if DBG: print('pickup at', i+1, 'ran out, reset')
            pickups[i] -= pcap
            pcap = cap
            ppoints.append(i+1)
        else:
            if DBG: print('pickup at', i+1, 'succeed')
            pcap -= pickups[i]
            pickups[i] = 0
            i -= 1
    
    if len(dpoints) < len(ppoints):
        dpoints += [0] * (len(ppoints) - len(dpoints))
    else:
        ppoints += [0] * (len(dpoints) - len(ppoints))
    
    answer = sum(max(a, b) * 2 for (a, b) in zip(dpoints, ppoints))
    
    
    return answer