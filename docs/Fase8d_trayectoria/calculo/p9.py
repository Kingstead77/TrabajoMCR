# Fase 8d: parada de bandeja XC y reparto SW (1 = plancha y cojin intercambiados)
import os,sys,io,contextlib
SW=int(os.environ.get('SW','0'))
with contextlib.redirect_stdout(io.StringIO()): exec(open('p7a.py').read())
PT7,VIA7,H2,dv,dg,PL=pickle.load(open('m7.pkl','rb'))
sg_=-1 if SW else 1
def vv(p,yaws=(0,180)): return [sh(M,np.array([0,0,PLATO])) for M in vs(p,up,yaws)]
D={'DepPlancha':vv(np.array([XC+sg_*.245,-2.054,.445])),'DepCojin':vv(np.array([XC-sg_*.2225,-2.054,.485])),
   'DepRep1':T['DepRep1'][0],'DepRep2':T['DepRep2'][0]}
def cd(nm):
    o=[]
    if nm in D:
        for M in D[nm]:
            A=sh(M,.15*up)
            for q in allq(B2,A):
                L=line(B2,A,M,q)
                if L is not None: o.append((q,q,L[-1],A,M))
    elif nm=='Home': o=[(H2,)*3]
    elif nm in('V','G','V2','G2'): d=dv if nm[0]=='V' else dg; o=[(d[2],)*3]
    else:
        y,q0,e,A,M,v=PT7[nm]
        for q in allq(B2,A):
            L=line(B2,A,M,q)
            if L is not None: o.append((q,q,L[-1],A,M))
    return o
S=['Home','Plancha','DepPlancha','Cojin5','DepCojin','V','G','Reposa','DepRep1','Reposa','DepRep2','G2','V2','Home']
def solve_():
    C=[cd(s) for s in S]
    if any(not c for c in C): return None,[s for s,c in zip(S,C) if not c]
    # Reposa y puntos repetidos: misma postura (se prueba cada opcion de Reposa)
    best=None
    for r in C[7]:
        CC=[[r] if s=='Reposa' else c for s,c in zip(S,C)]
        b=[0.];bk=[]
        b=[0. for _ in CC[0]]
        for i in range(1,len(CC)):
            nb=[];p=[]
            for c in CC[i]:
                v=[b[j]+cost(a[1],c[1]) for j,a in enumerate(CC[i-1])];j=int(np.argmin(v));nb.append(v[j]+1e-3*(abs(c[1][3])+.3*abs(c[1][5]))+5e-3*max(0,abs(c[1][0])-176));p.append(j)
            b=nb;bk.append(p)
        j=int(np.argmin(b))
        if best is None or b[j]<best[0]:
            path=[]
            for i in range(len(CC)-1,-1,-1):
                path.append(CC[i][j]); j=bk[i-1][j] if i else 0
            best=(min(b),path[::-1])
    return best
b=solve_()
if b[0] is None: print('XC',XC,'SW',SW,'inalcanzable',b[1]); sys.exit()
P=b[1]
g1=[p[1][0] for p in P]
print(f'XC {XC} SW {SW} giro total eje1 {np.abs(np.diff(g1)).sum():.0f}  tiempo ejes {sum(t(a[1],c[1]) for a,c in zip(P,P[1:])):.1f}')
print('  ',' '.join(f'{s}:{x:.0f}' for s,x in zip(S,g1)))
if __name__=='__main__' and len(os.environ.get('V',''))==0: pickle.dump((XC,SW,S,P),open(f'q_{XC}_{SW}.pkl','wb'))
