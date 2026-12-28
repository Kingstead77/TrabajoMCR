# Choques del recorrido real de la fase 7 (ventosa con plato, herramientas aparcadas)
exec(open('p7a.py').read())
PT,VIA,H2,dv,dg,PL=pickle.load(open('m7.pkl','rb'))
F='/mnt/user-data/uploads/Trabajo/docs/Fase7_cambioHerramienta/resultados/traza_Montaje.txt'
a=[l.strip().split(';') for l in open(F) if l.count(';')==7]
t_=np.array([float(x[0]) for x in a]);ps=[x[1] for x in a];q=np.array([[float(v) for v in x[2:]] for x in a])
ok=np.diff(t_)>.05
v=np.abs(np.diff(q,axis=0))[ok]/np.diff(t_)[ok][:,None]
fw=[]
for x in q:
    r=np.radians(x);pw=fk(r,True)[3];fw.append(pw[0]*math.cos(r[0])+pw[1]*math.sin(r[0]))
print('min',q.min(0),'max',q.max(0),'\nvmax/s',v.max(0).round(0),'muneca delante min',round(min(fw),3),'duracion',t_[-1])
park=lambda m,x,y:(lambda g:(g.apply_transform(cam(x,y,1)),g)[1])(m.copy())
pv={'vent_ap':park(ven7,XV,YV)};pg={'garra_ap':park(tool,XG,YG)}
near=lambda x,g:np.abs(x-g)[:5].max()<1.0
up=lambda k:Q.PAY0[k].copy().apply_translation([0,0,PLATO])
PAY={'pl':up('pl'),'co':up('co'),'cj':up('cj'),'rp':Q.PAY0['rp']}
PK={'Plancha':'pl','Cojin5':'co','Reposa':'rp','Caja':'cj'}
DR=['DepPlancha','DepCojin','DepRep1','DepRep2','AGV1','AGV2','AGV3']
W={n:PT[n][2] for n in list(PK)+DR}
tl='V';st=None;nb=0;last=None;seq=[];log={};cache={};N=0;mind=9
prev=None
def env(tl,nb):
    k=(tl,nb)
    if k not in cache:
        e={**Q.fix,**Q.box2(nb)}
        if tl!='V': e.update(pv)
        if tl!='G': e.update(pg)
        cache[k]=cm_of(e)
    return cache[k]
for i,(x0,x1) in enumerate(zip(q,q[1:])):
    m=max(1,int(np.abs(x1-x0).max()/2))
    for s in range(m):
        x=x0+(x1-x0)*s/m
        hit=None
        for n,g in W.items():
            if near(x,g): hit=n
        if near(x,dv[1]) and 'Camb' in ps[i]: hit='CV'
        if near(x,dg[1]) and 'Camb' in ps[i]: hit='CG'
        if hit and hit!=last:
            seq.append(hit)
            if hit=='CV': tl=None if ps[i]=='CambGarra' else 'V'
            elif hit=='CG': tl='G' if ps[i]=='CambGarra' else None
            elif hit in PK: st=PK[hit]
            else:
                st=None
                if hit.startswith('AGV'): nb=int(hit[3])%3
        if hit: last=hit; continue
        tool_={'V':ven7,'G':tool,None:None}[tl]
        T=fk(np.radians(x))[:3,3]
        nr=min(np.linalg.norm(T-fk(np.radians(g))[:3,3]) for g in W.values())
        pay=PAY[st] if st and nr>.10 else None
        o,w=free(B2,x,tool_ if nr>.10 else None,pay,env(tl,nb),Q.own); N+=1
        if not o: log.setdefault((ps[i],tl,st,str(w)),[]).append((round(float(t_[i]),1),x.round(0).tolist()))
print('puntos',N,'secuencia',seq)
for k,v_ in log.items(): print('CHOQUE',k,len(v_),v_[0],v_[-1])
if not log: print('sin choques en el recorrido real')
