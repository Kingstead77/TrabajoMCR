from model import *
rot=lambda M,l:(M@np.append(l,1))[:3]
def part(X,Y,Z,T):return fr(X,Y,Z,T)
RK=lambda f,M:(lambda m:(m.apply_scale(.001),m.apply_transform(M),m)[2])(trimesh.load(D+f))
rack=part([.6978,-.7163,0],[.7163,.6978,0],[0,0,1],[1.2092,1.2751,.0137])
def tubo(k): return part([.7117757,-.7024068,0],[.7024068,.7117757,0],[0,0,1],[1.2259202-.02*k,1.5011971+.02*k,.910921+.01*k])
def vari(k): return part([.7071068,-.7071068,0],[.7071068,.7071068,0],[0,0,1],[1.2402654-.015*k,1.5436176+.015*k,.6856568+.01*k])
cT=[-.0117,.045,.010]; cV=[.0072556,.009,.00446]
G=.127 # profundidad de agarre propuesta (centro de la barra)
def tcp(z,y,p,off=(0,0,G)):
    z=n(z);y=n(y-np.dot(y,z)*z);x=np.cross(y,z);M=fr(x,y,z,[0,0,0]);M[:3,3]=np.array(p)-M[:3,:3]@np.array(off);return M  # brida en mundo
P1={}
Xr=np.array([.7117757,-.7024068,0]);Yb=np.array([.7024068,.7117757,0]);up=np.array([0,0,1.])
# agarre frontal: tool z = -Xr ; x herramienta vertical. barra pegada al dedo inferior
for nm,pt,c,off in (('tubo',tubo,cT,.027),('varilla',vari,cV,.0304)):
    p=rot(pt(0),c)
    for flip in (1,-1):
        z=-Xr; y=flip*Yb; x=np.cross(y,z); s=-np.sign(x[2])  # lado x que apunta abajo
        o=(s*off,0,G+(0 if nm=='tubo' else .0))
        P1[f'pick_{nm}_f{flip}']=tcp(z,y,p,o)
        P1[f'pick_{nm}_apr_f{flip}']=tcp(z,y,p+.15*Xr,o)
        P1[f'pick_{nm}_sube_f{flip}']=tcp(z,y,p+.06*up,o)
# bandeja tubos: suelo a +10 mm, interior 350x1100, y cercano = -0.257+0.175
cx,cy,zf=2.0846,-.2572,.412+.010
near=cy+.175
slots=[14,60,106,152,198,246,289,331]; offs=[1]*7+[-1]
for i,(s,o) in enumerate(zip(slots,offs)):
    r,of=((.013,.027) if i<5 else (.0096,.0304))
    p=np.array([cx,near-s/1000,zf+r]); g=.140-r-.0005
    for flip in (1,-1):
        z=-up;y=np.array([flip,0,0]);x=np.cross(y,z) # x mundo = ?
        far=np.array([0,-1,0]); sg=np.sign(np.dot(x,far))*o # barra pegada al dedo lejano (o=1)
        P1[f'place_{i+1}_f{flip}']=tcp(z,y,p,(sg*of,0,g)); P1[f'place_{i+1}_apr_f{flip}']=tcp(z,y,p+.15*up,(sg*of,0,g))
P2={}
zd=-up
def vent(nm,p,nrm,yaw0,ang=(0,90,180,270)):
    for a in ang:
        t=np.cross([0,0,1],nrm) if abs(nrm[2])<.999 else np.array([1.,0,0]); t=n(t); b=np.cross(nrm,t)
        y=math.cos(math.radians(a+yaw0))*t+math.sin(math.radians(a+yaw0))*b
        P2[f'{nm}_a{a}']=tcp(-np.array(nrm),y,p,(0,0,.120)); P2[f'{nm}_apr_a{a}']=tcp(-np.array(nrm),y,np.array(p)+.15*np.array(nrm),(0,0,.120))
nP=np.array([.2518186,.5152942,.8191821])
def pl(k):return part([.8984552,-.4390652,0],[.3596744,.7359984,-.5735335],nP,[1.6942127+.005539*k,-4.0710924+.011337*k,.5321352+.018021*k])
vent('plancha_1',rot(pl(0),[.0125,.0140,.020]),nP,0); vent('plancha_5',rot(pl(4),[.0125,.0140,.020]),nP,0)
for k,z in ((1,.47546),(5,.67546)): vent(f'cojin_{k}',np.array([2.2138+.1566,-4.11094-.1527,z+.0604]),up,0)
nR=np.array([-.2471911,.4197515,.87333]);xR=np.array([-.4431667,.7525347,-.4871291]);yR=np.array([-.8616843,-.5074447,0])
pr=rot(part(xR,yR,nR,[2.995116,-4.005299,.5485875]),[.0003,.0074,.013])
for f in (1,-1):
    for nm,d in (('',0),('_apr',.15)): P2[f'reposa{nm}_f{f}']=tcp(-nR,f*yR,pr+d*nR,(0,0,.127))
# bandeja montaje, pose actual: interior x 1.909..2.909, y -2.479..-1.829, suelo .425
vent('dep_cojin',[2.135,-2.060,.425+.060],up,0); vent('dep_plancha',[2.655,-2.115,.425+.020],up,0)
for i,yy in enumerate((-2.429,-2.324)):
    for f in (1,-1):
        for nm,d in (('',0),('_apr',.15)): P2[f'dep_reposa{i+1}{nm}_f{f}']=tcp(-up,np.array([f,0,0]),np.array([2.41,yy,.425+.013+d]),(0,0,.127))
hb=.250
vent('caja_cinta',[2.40,-2.154,.415+hb],up,0)
for k in (1,2,3): vent(f'caja_agv_{k}',[1.324,-3.247,.370+hb*k],up,0)
# cambiador, ambas horizontales (z=+X mundo), y vertical; PB = adaptador 40 mm
for nm,yy in (('ventosa',-3.1088),('garra',-3.6586)):
    for a in (0,90,180,270):
        y=np.array([0,math.cos(math.radians(a)),math.sin(math.radians(a))])
        for t,d in (('',0),('_apr',.15)): P2[f'camb_{nm}{t}_a{a}']=tcp([1,0,0],y,[3.293,yy,.946+d],(0,0,.040))
