s=open('seqt.py').read(); s=s.split("names=['Home']")[0]; exec(s)
names,path,out=pickle.load(open('t.pkl','rb'))
exec(open('chk4.py').read().split("PT,VIA,H=")[0].split("from plan import *")[1])
t_,q=rd('traza_Tubos.txt');stats('Tubos',t_,q)
pts={n_:path[i][2] for i,n_ in enumerate(names) if n_!='Home'}
st=None;last=None;seq=[];log={}
for a,b in zip(q,q[1:]):
    m=max(1,int(np.abs(b-a).max()/4))
    for s_ in range(m):
        x=a+(b-a)*s_/m
        d={n_:np.abs(x-v)[:5].max() for n_,v in pts.items()};n_=min(d,key=d.get)
        if d[n_]<1.0:
            if n_!=last: seq.append(n_)
            last=n_; st={'PickTubo':'t','PickVarilla':'v'}.get(n_); continue
        nr=min(np.linalg.norm(fk(np.radians(x))[:3,3]-fk(np.radians(v))[:3,3]) for v in pts.values())
        ok,w=free(B1,x,tool if nr>.10 else None,PAY[st] if st and nr>.10 else None,E,own)
        if not ok: log.setdefault((last,st,str(w)),[]).append(x.round(0).tolist())
print(seq)
for k,v in log.items(): print('CHOQUE',k,len(v),v[0])
if not log: print('sin choques en el recorrido real')
