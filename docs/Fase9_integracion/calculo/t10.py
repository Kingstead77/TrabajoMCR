exec(open('t9.py').read().split("if __name__=='__main__':")[0])
f=lambda D:(lambda m:(round(m[0]*1000,1),m[1],m[2]))(min(D,key=lambda x:x[0]))
def seg_(a,b,bar,rel,n=30): return [dist(a+(b-a)*s,bar,rel) for s in np.linspace(0,1,n)]
print('via actual varilla, tramo a tramo')
p=path[names.index('PickVarilla')];qp=np.array(p[2]);M=B1@fk(np.radians(qp))
rel=np.linalg.inv(B1@TL(np.radians(qp))[6])@g.world(vari[0],[t for t in np.arange(0,60,.1) if abs(np.linalg.det(g.world(vari[0],t)[:3,:3]))>.1][0])
q1=np.array(p[3]);D=seg_(q1,JP['PickVarilla'],vari,rel,31);print([(i/30,round(d[0]*1000)) for i,d in enumerate(D)][:16])
for n_,bar,L,rets,vias in (('PickVarilla',vari,.095,(.15,.2,.22,.25),[(10,15,45),(10,0,45),(10,0,60),(5,0,45),(10,-15,60),(15,0,45),(0,-15,60)]),):
    p=path[names.index(n_)];qp=np.array(p[2]);M=B1@fk(np.radians(qp))
    t0=[t for t in np.arange(0,60,.1) if abs(np.linalg.det(g.world(bar[0],t)[:3,:3]))>.1][0];rel=np.linalg.inv(B1@TL(np.radians(qp))[6])@g.world(bar[0],t0)
    l2=line(B1,M,sh(M,L*up),qp,12);sl=path[names.index('Slot1' if n_=='PickTubo' else 'Slot6')][1]
    for r in rets:
        l3=line(B1,sh(M,L*up),sh(M,L*up+r*Xr),l2[-1],15)
        if not l3: print(n_,r,'no');continue
        a=l3[-1]
        for v in vias:
            j5=90-v[1]-v[2];jp=np.array([v[0],v[1],v[2],0,j5,JP[n_][5]],float)
            d=f(seg_(a,jp,bar,rel,26));e=f(seg_(jp,np.array(sl),bar,rel,16));tt=np.max(np.abs(jp-a)/[250,220,300,450,400,700.])+np.max(np.abs(np.array(sl)-jp)/[250,220,300,450,400,700.])
            print(n_,'ret %d'%(r*1000),'via',v,'| a via',d,'| a hueco',e,'t %.2f'%tt)
