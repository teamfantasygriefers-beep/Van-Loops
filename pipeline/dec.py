def dec(t):
    i=la=lo=0; o=[]
    while i<len(t):
        v=[]
        for _ in (0,1):
            r=sh=0
            while True:
                b=ord(t[i])-63; i+=1; r|=(b&31)<<sh; sh+=5
                if b<32: break
            v.append(~(r>>1) if r&1 else r>>1)
        la+=v[0]; lo+=v[1]; o.append((lo/1e5,la/1e5))
    return o
