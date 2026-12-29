# Choques del recorrido real de la fase 8d con piezas verdaderas
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('f9a.py').read())
import collections
F0='/mnt/user-data/uploads/Trabajo/docs/Fase8d_trayectoria/resultados/traza_Montaje.txt'
a=[l.strip().split(';') for l in open(F0) if l.count(';')==7]
t_=np.array([float(x[0]) for x in a]);ps=[x[1] for x in a];q=np.array([[float(v) for v in x[2:]] for x in a])
v=np.abs(np.diff(q,axis=0))/np.diff(t_)[:,None]
fw=[]
for x in q:
    r=np.radians(x);pw=fk(r,True)[3];fw.append(pw[0]*math.cos(r[0])+pw[1]*math.sin(r[0]))
print('ejes min',q.min(0),'max',q.max(0),'\nvmax/s',v.max(0).round(0),'muneca delante min',round(min(fw),3),'duracion',t_[-1])
def shrink(m,d=.0012):
    c=m.bounds.mean(0);e=m.extents;m=m.copy();m.apply_translation(-c);m.apply_scale((e-d)/e);m.apply_translation(c);return m
inB=lambda mesh,Mp,p:(lambda m:(m.apply_transform(np.linalg.inv(F(p))@Mp),m)[1])(mesh.copy())
PAY={'pl':shrink(inB(L('planchaMadera.stl'),PL6,'Plancha')),'co':shrink(inB(L('cojin.stl'),CJ(5),'Cojin5')),'rp':shrink(inB(L('reposabrazos.stl'),R1_,'Reposa')),
     'cj':shrink(bx([0,0,.148+.125],[.65,.65,.25]))}
park=lambda m,x,y:(lambda g:(g.apply_transform(cam(x,y,1)),g)[1])(m.copy())
pv={'vent_ap':park(ven7,XV,YV)};pg={'garra_ap':park(tool,XG,YG)}
rep0=L('reposabrazos.stl');rep0.apply_transform(R1_)
base0={k:v for k,v in Q.fix.items() if not k.startswith(('coj','pl')) and k!='bandeja'}
base0.update({k:v for k,v in Q.fix.items() if k in('pl0','pl1','pl2','pl3')})
pl4={'pl4':Q.fix['pl4']};coj={k:Q.fix[f'coj{k-1}'] for k in range(1,6)}
P={n:F(n)[:3,3] for n in ('Plancha','Cojin5','Reposa','Caja','DepPlancha','DepCojin','DepRep1','DepRep2','AGV1','AGV2','AGV3')}
cajaC=(lambda m:(m.apply_transform(F('Caja')),m)[1])(bx([0,0,.148+.125],[.65,.65,.25]))
tl='V';st=None;niv=5;nb=0;puestas=set();caja=False;last=None;seq=[];log=collections.OrderedDict();cache={};N=0
def env(cer):
    k=(tl,niv,nb,frozenset(puestas),caja,st,cer)
    if k in cache: return cache[k]
    e=dict(base0);e.update(Q.box2(nb))
    if tl!='V': e.update(pv)
    if tl!='G': e.update(pg)
    if not(cer=='Plancha' or st=='pl'): e.update(pl4)
    if not(cer=='Reposa' or st=='rp'): e['rep0']=rep0
    for i in range(1,niv+1):
        if not(cer=='Cojin' and i==niv and st is None): e[f'coj{i}']=coj[i]
    if caja:
        if not(cer=='Caja' or st=='cj'): e['cajaCinta']=cajaC
    else:
        e['bandeja']=Q.fix['bandeja']
        for p in puestas:
            if p!=cer: e['en_'+p]=dep[{'DepPlancha':'plancha','DepCojin':'cojin5','DepRep1':'rep1','DepRep2':'rep2'}[p]]
    cache[k]=cm_of(e);return cache[k]
for i,(x0,x1) in enumerate(zip(q,q[1:])):
    m=max(1,int(np.abs(x1-x0).max()/1.5))
    for s in range(m):
        x=x0+(x1-x0)*s/m; T=(B2@fk(np.radians(x)))[:3,3]; hit=None;cer=None
        for n,p in P.items():
            d=np.linalg.norm(T-p)
            if d<.0025: hit=n
            if n!='Cojin5' and d<.10: cer=n
        if np.linalg.norm(T-P['Cojin5']+[0,0,.05*(5-niv)])<.0025: hit='Cojin'
        elif hit=='Cojin5': hit=None
        if np.hypot(*(T-P['Cojin5'])[:2])<.005 and T[2]<P['Cojin5'][2]-.05*(5-niv)+.10: cer='Cojin'
        if 'Camb' in ps[i]:
            if np.abs(x-dv[1])[:5].max()<1: hit='CV'
            if np.abs(x-dg[1])[:5].max()<1: hit='CG'
        if hit and hit!=last:
            seq.append(hit+(str(niv) if hit=='Cojin' else ''))
            if hit=='CV': tl=None if ps[i]=='CambGarra' else 'V'
            elif hit=='CG': tl='G' if ps[i]=='CambGarra' else None
            elif hit=='Plancha': st='pl'
            elif hit=='Cojin': st='co';niv-=1
            elif hit=='Reposa': st='rp'
            elif hit=='Caja': st='cj'
            else:
                st=None
                if hit.startswith('Dep'): puestas.add(hit)
                if hit=='DepCojin' and niv==0: niv=5
                if hit=='DepRep2': pass
                if hit.startswith('AGV'): nb=int(hit[3])%3;caja=False;puestas=set()
            if hit=='CV' and ps[i]=='CambVent': caja=True;puestas=set()
            last=hit
        if hit: last=hit;continue
        tm={'V':ven7,'G':tool,None:None}[tl]
        o,w=free(B2,x,tm,PAY[st] if st else None,env(cer),Q.own);N+=1
        if not o: log.setdefault((ps[i],tl,st,cer,str(w)),[]).append((round(float(t_[i]),1),x.round(0).tolist()))
print('puntos',N);print('secuencia',' '.join(seq))
for k,v_ in log.items(): print('CHOQUE',k,len(v_),v_[0],v_[-1])
if not log: print('sin choques')
