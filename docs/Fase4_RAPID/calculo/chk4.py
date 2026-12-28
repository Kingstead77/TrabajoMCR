import sys;sys.argv=['x','.08']
import seqm2 as Q
from plan import *
R='/mnt/user-data/uploads/Trabajo/docs/Fase4_RAPID/resultados/'
def rd(f):
    a=[l.strip().split(';') for l in open(R+f) if l.count(';')==7]; return np.array([float(x[0]) for x in a]),np.array([[float(v) for v in x[2:]] for x in a])
def stats(n_,t_,q):
    v=np.abs(np.diff(q,axis=0))/np.diff(t_)[:,None]
    fw=[]; 
    for a in q:
        r=np.radians(a);pw=fk(r,True)[3]; fw.append(pw[0]*math.cos(r[0])+pw[1]*math.sin(r[0]))
    print(n_,'min',q.min(0),'max',q.max(0),'\n  vmax/s',v.max(0).round(0),' muneca delante min(m)',round(min(fw),3),' duracion',t_[-1])
PT,VIA,H=pickle.load(open('m2.pkl','rb'))
t_,q=rd('traza_Montaje.txt');stats('Montaje',t_,q)
def dense(q):
    for a,b in zip(q,q[1:]):
        m=max(1,int(np.abs(b-a).max()/4))
        for s in range(m): yield a+(b-a)*s/m
near=lambda a,n_:np.abs(a-PT[n_][2])[:5].max()<1.0
PK={'Plancha':(ven,'pl'),'Cojin5':(ven,'co'),'Reposa':(tool,'rp'),'Caja':(ven,'cj')}
DR=['DepPlancha','DepCojin','DepRep1','DepRep2','AGV1','AGV2','AGV3']
def simM(q):
    st=None;tl=ven;nb=0;log={};last=None;seq=[]
    env0={k:v for k,v in Q.fix.items() if k!='bandeja'}; conB=cm_of({**env0,'bandeja':Q.fix['bandeja'],**Q.box2(0)}); 
    cache={}
    phase='tray'
    for a in dense(q):
        hit=None
        for n_ in list(PK)+DR:
            if near(a,n_): hit=n_
        if hit and hit!=last:
            seq.append(hit)
            if hit in PK: tl,st=PK[hit]
            else:
                st=None
                if hit.startswith('AGV'): nb=int(hit[3])%3
                if hit=='DepCojin': tl=tool
                if hit=='DepRep2': tl=ven
        if hit: last=hit; continue   # apoyado
        key=(nb,)
        if key not in cache: cache[key]=cm_of({**Q.fix,**Q.box2(nb)})
        # cerca del punto (bajada/subida) no se comprueba la pieza contra lo que la rodea
        nr=min(np.linalg.norm((fk(np.radians(a))[:3,3]-fk(np.radians(PT[n_][2]))[:3,3])) for n_ in list(PK)+DR)
        pay=Q.PAY0[st] if st and nr>.10 else None
        ok,w=free(B2,a,tl if nr>.10 else None,pay,cache[key],Q.own)
        if not ok: log.setdefault((last,st,str(w)),[]).append(a.round(0).tolist())
    print('secuencia',seq)
    for k,v in log.items(): print('CHOQUE',k,len(v),v[0])
    if not log: print('sin choques en el recorrido real')
simM(q)
