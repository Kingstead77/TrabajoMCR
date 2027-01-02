from lib import *
import pickle,sys
S,P=pickle.load(open('/home/claude/f9/barrido.pkl','rb'));D='/mnt/user-data/outputs/f12/'
out={}
# ---------- limites (mm) ----------
FX0,FX1,FY0,FY1=-600,6500,-6000,2900
HE=(-1200,700)      # hueco este (AGV tubos)
HO=(-4050,-2450)    # hueco oeste (AGV montaje)
SX0,SX1,SY0,SY1=-6000,8500,-8600,5300
# ---------- suelo ----------
m=M('deco_suelo');Z0,Z1=-20,3
slab=sbox(SX0,SY0,SX1,SY1);celda=sbox(FX0,FY0,FX1,FY1)
def huella(k,ex):
    q=P[k][:,:2]*1000
    from scipy.spatial import cKDTree
    pts=np.unique((q/60).round(),axis=0)*60
    return unary_union([Point(a).buffer(60,4) for a in pts]).buffer(600,8).buffer(-600+ex,8).simplify(8)
def via(L): return LineString(L).buffer(530,cap_style='flat',join_style='round',quad_segs=24)
arco=[(6116+1000*math.sin(t),680-1000*math.cos(t)) for t in np.linspace(0,math.pi/2,25)]
c1=via([(4700,-320)]+arco+[(7116,3860)]);c2=via([(1960,-3247),(-4380,-3247)])   # recta alargada: recorrido del AGV 5 m
carril=unary_union([c1,c2]);borde=carril.difference(carril.buffer(-70))
def rayas(P,p=160):
    a=P.bounds;L=[]
    for i in np.arange(a[0]-(a[3]-a[1])-p,a[2]+p,2*p):
        h=a[3]-a[1];L.append(Polygon([(i,a[1]),(i+p,a[1]),(i+p+h,a[3]),(i+h,a[3])]))
    return P.intersection(unary_union(L))
def marco(x0,y0,x1,y1,w): return sbox(x0,y0,x1,y1).difference(sbox(x0+w,y0+w,x1-w,y1-w))
hz=unary_union([marco(1480,360,2560,1300,110),marco(2020,-3680,2760,-2830,90)]).difference(carril)
hz=unary_union([hz,sbox(FX1-60,HE[0],FX1+60,HE[1]).difference(c1.buffer(0)),sbox(FX0-60,HO[0],FX0+60,HO[1]).difference(c2)])
hn=rayas(hz);ha=hz.difference(hn)
zonas=unary_union([marco(1250,-7500,5450,-6250,70),marco(5850,-7900,7350,-6400,70)])
# salida de la curva: discontinua
sal=marco(4950,-5700,6350,-4300,70);dis=unary_union([sbox(4900+i*300,-5800,4900+i*300+170,-4200) for i in range(6)]+[]);dis2=unary_union([sbox(4900,-5800+i*300,6400,-5800+i*300+170) for i in range(6)])
lx=unary_union([sbox(4950,-5700,6350,-5630),sbox(4950,-4370,6350,-4300)]).intersection(dis);ly=unary_union([sbox(4950,-5700,5020,-4300),sbox(6280,-5700,6350,-4300)]).intersection(dis2)
zonas=unary_union([zonas,lx,ly]).difference(carril).difference(hz)
tx=unary_union([texto('TUBOS',520,4550,1750),texto('MONTAJE',480,2300,-5300),texto('ENTREGA DE TUBOS',230,4750,4450),texto('CONTROL',300,0,-6900),texto('SALIDA',190,5650,-5050)])
tx=tx.difference(carril)
bl=unary_union([borde,tx]).difference(hz)
am=unary_union([zonas,ha]).difference(bl)
paso=unary_union([sbox(-2150,y,-1250,y+130) for y in np.arange(-3247-455,-3247+460,260)])
bl=unary_union([bl,paso]).difference(hn)
oc=unary_union([bl,am,hn])
m.ext(bl,Z0,Z1,'blanco');m.ext(am,Z0,Z1,'amarillo');m.ext(hn,Z0,Z1,'negro')
m.ext(carril.difference(oc),Z0,Z1,'carril');m.ext(celda.difference(unary_union([oc,carril])),Z0,Z1,'celda')
m.ext(slab.difference(unary_union([oc,carril,celda])),Z0,Z1,'suelo')
out['suelo']=m
# ---------- vallado ----------
m=M('deco_vallado');H=2000
def poste(x,y,h=H,c='amarillo'): m.box(x-30,x+30,y-30,y+30,3,h,c);m.box(x-70,x+70,y-70,y+70,3,13,c)
def panel(a,b):
    a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);u=(b-a)/L;n=np.array([-u[1],u[0]])
    def pl(s0,s1,z0,z1,g,c):
        x=box((s1-s0,2*g,z1-z0));x.apply_translation(((s0+s1)/2,0,(z0+z1)/2));T=np.eye(4);T[:2,0]=u;T[:2,1]=n;T[:2,3]=a;x.apply_transform(T);m.add(x,c)
    p0,p1=35,L-35
    for z in (180,1040,1950): pl(p0,p1,z-15,z+15,12,'amarillo')
    k=max(1,int(round((p1-p0)/95)))
    for s in np.linspace(p0,p1,k+1)[1:-1]: pl(s-2.5,s+2.5,195,1935,2.5,'malla')
    for z in np.arange(195+215,1935,215):
        if abs(z-1040)>60: pl(p0,p1,z-2.5,z+2.5,2,'malla')
def tramo(a,b):
    a,b=np.array(a,float),np.array(b,float);k=max(1,int(np.ceil(np.linalg.norm(b-a)/1500)))
    q=[a+(b-a)*i/k for i in range(k+1)]
    for r in q: post.add(tuple(r.round(1)))
    for r,s in zip(q[:-1],q[1:]): panel(r,s)
post=set();PX=(-100,900)
tramo((FX0,FY1),(FX1,FY1));tramo((FX1,FY1),(FX1,HE[1]));tramo((FX1,HE[0]),(FX1,FY0))
tramo((FX0,FY1),(FX0,HO[1]));tramo((FX0,HO[0]),(FX0,FY0));tramo((FX0,FY0),(PX[0],FY0));tramo((PX[1],FY0),(FX1,FY0))
panel((PX[0],FY0),(PX[1],FY0))
for q in post: poste(*q)
# puerta: bisagras, cerradura y tirador
for z in (400,1600): m.box(PX[0]+20,PX[0]+90,FY0-45,FY0-15,z,z+120,'grisosc')
m.box(PX[1]-130,PX[1]-30,FY0-60,FY0-12,980,1180,'grisosc');m.box(PX[1]-150,PX[1]-125,FY0-95,FY0-60,950,1210,'metal')
# barreras fotoelectricas en los huecos
for x,ys in ((FX1,HE),(FX0,HO)):
    for y,s in ((ys[0]-0,1),(ys[1],-1)):
        yy=y+s*75;m.box(x-45,x+45,yy-35,yy+35,3,1500,'amarillo');m.box(x-20,x+20,min(yy+s*35,yy+s*38),max(yy+s*35,yy+s*38),150,1420,'negro');m.box(x-46,x+46,yy-36,yy+36,1430,1500,'negro')
# setas de emergencia
def seta(x,y,z): m.box(x-55,x+55,y-75,y,z-55,z+55,'amarillo');m.cyl((x,y-75,z),(x,y-95,z),22,'grisosc');m.cyl((x,y-95,z),(x,y-120,z),38,'rojo')
seta(PX[1]+100,FY0-30,1100)
def seta_x(x,y,z,s): m.box(min(x,x+s*75),max(x,x+s*75),y-55,y+55,z-55,z+55,'amarillo');m.cyl((x+s*75,y,z),(x+s*120,y,z),38,'rojo')
seta_x(FX1+30,HE[1]+150,1100,1);seta_x(FX0-30,HO[1]+150,1100,-1)
# carteles (miran al sur)
def cartel(xc,zc,w,h,fondo,L,cf,y=FY0-20,marcoC='blanco'):
    T=frente(y);m.ext(sbox(xc-w/2,zc-h/2,xc+w/2,zc+h/2),0,6,fondo,T)
    for t,hh,dz in L: m.ext(texto(t,hh,xc,zc+dz),6,9,cf,T)
cartel(400,1500,620,360,'rojo',[('PROHIBIDO',62,90),('EL PASO',62,0),('ROBOTS EN MARCHA',34,-100)],'blanco')
cartel(1650,1600,560,300,'azul',[('CASCO Y GAFAS',44,50),('OBLIGATORIOS',44,-50)],'blanco')
T=frente(FY0-20);xc,zc=5650,1560
m.ext(Polygon([(xc-260,zc-210),(xc+260,zc-210),(xc,zc+240)]).buffer(30),0,6,'negro',T);m.ext(Polygon([(xc-225,zc-190),(xc+225,zc-190),(xc,zc+200)]).buffer(12),6,9,'amarillo',T);m.ext(texto('!',240,xc,zc-60),9,12,'negro',T)
out['vallado']=m
# ---------- empaquetado ----------
m=M('deco_empaquetado')
def pale(x,y,n,l=1200,w=800):
    for d in (-w/2+50,0,w/2-50): m.box(x-l/2,x+l/2,y+d-50,y+d+50,3,103,'madera')
    for i in range(7): c=x-l/2+45+i*(l-90)/6;m.box(c-45,c+45,y-w/2,y+w/2,103,125,'madera')
    return 125
def caja(x,y,z,a=650,h=250): m.box(x-a/2,x+a/2,y-a/2,y+a/2,z,z+h,'carton');m.box(x-28,x+28,y-a/2-1.5,y+a/2+1.5,z+h*.55,z+h+1.5,'cinta')
for x,n in ((-1600,4),(-2650,3)):
    z=pale(x,-1620,n,900,900)
    for i in range(n): caja(x,-1620,z+i*250)
# mesa de trabajo con caja abierta, precinto y monitor de etiquetas
x0,x1,y0,y1=-2900,-1300,-5500,-4750
m.box(x0,x1,y0,y1,720,765,'madera')
for x in (x0+40,x1-40):
    for y in (y0+40,y1-40): m.box(x-30,x+30,y-30,y+30,3,720,'grisosc')
m.box(x0+60,x1-60,y0+60,y1-60,200,225,'gris');m.box(x0,x1,y1-30,y1,765,1250,'gris')
caja(-2450,-5130,765,520,220);m.cyl((-1750,-5250,765),(-1750,-5250,815),60,'cinta',24);m.cyl((-1600,-5200,765),(-1600,-5200,815),60,'cinta',24)
m.box(-1720,-1420,-5000,-4960,850,1050,'negro');m.box(-1710,-1430,-5003,-5000,860,1040,'pantalla');m.box(-1590,-1550,-4990,-4960,765,860,'negro')
caja(-2500,-5130,225,420,200);caja(-1900,-5130,225,420,200)
out['empaquetado']=m
# ---------- estanteria de entrega de tubos ----------
m=M('deco_estanteria');x0,x1,y0,y1=6350,8000,4080,4680
for x in (x0,x1):
    for y in (y0,y1): m.box(x-35,x+35,y-35,y+35,3,2050,'azul')
for z in (250,750,1250,1750):
    for y in (y0,y1): m.box(x0+35,x1-35,y-25,y+25,z-90,z,'naranja')
    m.box(x0+35,x1-35,y0+25,y1-25,z-20,z-2,'gris')
def band(xc,yc,z):
    m.box(xc-575,xc+575,yc-200,yc+200,z,z+12,'azul')
    for y in (yc-200,yc+185): m.box(xc-575,xc+575,y,y+15,z,z+25,'azul')
    for i in range(5): m.cyl((xc-450,yc-40+i*48,z+32),(xc+450,yc-40+i*48,z+32),20,'metal',12)
    for i in range(3): m.cyl((xc-430,yc-160+i*34,z+24),(xc+430,yc-160+i*34,z+24),10,'gris',10)
for z in (250,750,1250): band((x0+x1)/2,(y0+y1)/2,z)
m.box(x0+200,x1-200,y0-32,y0-26,1600,1720,'blanco')
m.ext(texto('BANDEJAS DE TUBOS',62,(x0+x1)/2,1660),32,35,'negro',frente(y0))
out['estanteria']=m
# ---------- puesto de control ----------
m=M('deco_control');YF=-7250;YB=-6440
for x,t in ((1500,'ROBOT TUBOS'),(2410,'ROBOT MONTAJE')):
    m.box(x,x+890,-7200,-6480,103,1140,'grisclaro');m.box(x+20,x+870,-7180,-6500,3,103,'grisosc')
    m.box(x+30,x+860,-7212,-7200,130,1110,'blanco');m.box(x+790,x+815,-7240,-7212,560,740,'negro')
    m.ext(texto(t,46,x+445,1010),12,15,'negro',frente(-7200))
    for i in range(6): m.box(x+120,x+500,-7216,-7212,220+i*40,236+i*40,'grisosc')
    m.cyl((x+140,-7212,860),(x+140,-7240,860),32,'rojo',20);m.cyl((x+240,-7212,860),(x+240,-7230,860),24,'verde',20);m.cyl((x+330,-7212,860),(x+330,-7230,860),24,'blanco',20)
# caja de contadores: caras y frente con ventanas
X0,X1=1480,3320;m.box(X0,X0+12,YF+12,YB,1150,2090,'azulosc');m.box(X1-12,X1,YF+12,YB,1150,2090,'azulosc');m.box(X0,X1,YB,YB+12,1150,2090,'azulosc');m.box(X0,X1,YF+12,YB,2078,2090,'azulosc');m.box(X0,X1,YF+12,YB,1150,1162,'azulosc')
TX={'T10':1862,'T1':2032,'M10':2442,'M1':2612,'C1':3010}
ZC=1555;YC=-6900
m.ext(sbox(X0,1150,X1,2090),0,12,'azulosc',frente(YF+12))
Tf=frente(YF+12)
m.ext(sbox(1600,1420,3200,1880).difference(sbox(1620,1440,3180,1860)),12,20,'blanco',Tf);m.ext(sbox(1620,1440,3180,1860),12,16,'negro',Tf)
m.ext(texto('PRODUCCIÓN',84,2400,1985),12,16,'blanco',Tf)
m.ext(texto('LUZ VERDE: ROBOT TRABAJANDO',36,2400,1330),12,16,'verde',Tf);m.ext(texto('LUZ ÁMBAR: ROBOT EN ESPERA',36,2400,1240),12,16,'amarillo',Tf)
# mesa del operario
m.box(3700,5150,-7250,-6550,720,755,'madera')
for x in (3740,5110):
    m.box(x-25,x+25,-7230,-6570,3,30,'grisosc');m.box(x-25,x+25,-6920,-6860,3,720,'grisosc')
for xc in (4130,4740):
    m.box(xc-280,xc+280,-6720,-6690,860,1190,'negro');m.box(xc-268,xc+268,-6723,-6720,872,1178,'pantalla');m.box(xc-25,xc+25,-6700,-6670,755,900,'negro');m.box(xc-110,xc+110,-6780,-6630,755,767,'negro')
T=frente(-6723)
for i,h in enumerate((60,95,140,110,170,200)): m.ext(sbox(3920+i*70,920,3965+i*70,920+h),0,2,'cian',T)
m.ext(texto('CÉLULA EN MARCHA',26,4740,1130),0,2,'cian',T);m.ext(sbox(4530,900,4950,1080).difference(sbox(4540,910,4940,1070)),0,2,'cian',T)
for x in (4600,4720,4840): m.ext(sbox(x-30,960,x+30,1020),0,2,'cian',T)
m.box(4180,4620,-7080,-6940,755,772,'negro');m.box(4700,4760,-7060,-6960,755,775,'negro')
m.box(3790,3900,-7050,-6940,755,820,'amarillo');m.cyl((3845,-6995,820),(3845,-6995,850),38,'rojo',20)
out['control']=m
# ---------- expositor ----------
m=M('deco_expositor');xc,yc=6600,-7150
m.cyl((xc,yc,3),(xc,yc,300),620,'azulosc',48);m.cyl((xc,yc,300),(xc,yc,330),650,'blanco',48)
s=trimesh.load('/mnt/user-data/uploads/Trabajo/SillaEscala.stl');s.apply_scale(10)
s.merge_vertices();s=s.simplify_quadric_decimation(face_count=9000) if len(s.faces)>9000 else s
s.apply_translation((xc,yc,330-s.bounds[0][2]));out['_silla']=s;m.add(s,'metal')
m.box(xc-430,xc+430,yc-700,yc-680,3,240,'blanco')
m.ext(texto('PRODUCTO',62,xc,160),0,4,'azulosc',frente(yc-700));m.ext(texto('TERMINADO',62,xc,75),0,4,'azulosc',frente(yc-700))
out['expositor']=m
# ---------- operario (mira a la celula) ----------
m=M('deco_operario');ox,oy=4430,-7680
for s in (-1,1):
    m.cap((ox+s*95,oy,95),(ox+s*95,oy,500),62,'azulosc');m.cap((ox+s*95,oy,500),(ox+s*88,oy,860),78,'azulosc')
    m.box(ox+s*95-52,ox+s*95+52,oy-90,oy+170,3,80,'negro')
    m.cap((ox+s*200,oy,1420),(ox+s*255,oy+40,1130),50,'naranja');m.cap((ox+s*262,oy+40,1130),(ox+s*190,oy+300,1010),42,'naranja');m.sph((ox+s*180,oy+350,1000),48,'piel')
b=capsule(height=360,radius=175,count=[20,20]);b.apply_translation((0,0,0));b.apply_scale((1.12,.72,1));b.apply_translation((ox,oy,1185));m.add(b,'naranja')
for z in (1090,1250): 
    q=cylinder(radius=177,height=45,sections=28);q.apply_scale((1.13,.74,1));q.apply_translation((ox,oy,z));m.add(q,'grisclaro')
m.cyl((ox,oy,1480),(ox,oy,1600),55,'piel');m.sph((ox,oy+5,1665),105,'piel',3,(.88,1,1.12) if 0 else (1,1,1))
h=icosphere(subdivisions=3,radius=128);h=h.slice_plane((0,0,0),(0,0,1),cap=False);h.apply_translation((ox,oy,1690));m.add(h,'amarillo')
m.cyl((ox,oy+22,1684),(ox,oy+22,1694),142,'amarillo',32)
m.box(ox-72,ox+72,oy+92,oy+112,1655,1690,'negro')
out['operario']=m
# ---------- peaton: cruza el pasillo del AGV en x=-1700, sale de y=-4750 mirando a +Y ----------
m=M('deco_peaton');px,py=-1700,-4750;q=lambda x,y,z:(px+x,py+y,z)
for s_,d in ((1,1),(-1,-1)):      # piernas en zancada
    m.cap(q(s_*95,0,860),q(s_*95,d*120,490),76,'azulosc');m.cap(q(s_*95,d*120,490),q(s_*95,d*230,95) if d>0 else q(s_*95,d*330,130),58,'azulosc')
    y=230 if d>0 else -330;z=3 if d>0 else 45;m.box(px+s_*95-50,px+s_*95+50,py+y-80,py+y+160,z,z+75,'negro')
    m.cap(q(s_*205,0,1420),q(s_*235,-d*130,1160),48,'azul');m.cap(q(s_*235,-d*130,1160),q(s_*215,-d*130+150,960),40,'azul');m.sph(q(s_*210,-d*130+190,920),45,'piel')
b=capsule(height=360,radius=170,count=[20,20]);b.apply_scale((1.1,.7,1));b.apply_translation(q(0,0,1185));m.add(b,'azul')
m.cyl(q(0,0,1480),q(0,0,1600),54,'piel');m.sph(q(0,8,1665),104,'piel',3)
h=icosphere(subdivisions=3,radius=127);h=h.slice_plane((0,0,0),(0,0,1),cap=False);h.apply_translation(q(0,0,1690));m.add(h,'blanco');m.cyl(q(0,22,1684),q(0,22,1694),140,'blanco',32)
out['peaton']=m
# ---------- balizas ----------
for k,(x,y) in dict(tubos=(2750,650),montaje=(3950,-3350)).items():
    m=M(f'deco_baliza_{k}');m.box(x-120,x+120,y-120,y+120,3,15,'grisosc');m.cyl((x,y,15),(x,y,1900),28,'metal',20)
    m.cyl((x,y,1900),(x,y,1950),95,'negro',32);m.cyl((x,y,2110),(x,y,2125),95,'negro',32);m.cyl((x,y,2285),(x,y,2325),95,'negro',32)
    out[f'baliza_{k}']=m
    a=M(f'luz_ambar_{k}');a.cyl((x,y,2125),(x,y,2285),90,'ambarosc',32);out[f'luz_ambar_{k}']=a
    v=M(f'luz_verde_{k}');v.cyl((x,y,1950),(x,y,2110),90,'verdeosc',32);out[f'luz_verde_{k}']=v
# ---------- tambores de los contadores: giran +36 grados por unidad alrededor de X en (0,YC,ZC) ----------
A=102.5/math.tan(math.pi/10);Rc=102.5/math.sin(math.pi/10)
print('apotema',A,'radio',Rc)
for k,x in TX.items():
    m=M(f'tambor_{k}');ang=[math.pi/10+i*math.pi/5 for i in range(10)]
    pol=Polygon([(Rc*math.cos(a),Rc*math.sin(a)) for a in ang])  # caras centradas en 0,36,...
    e=extrude_polygon(pol,150);e.apply_translation((0,0,-75));e.apply_transform(np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0],[0,0,0,1]],float));e.apply_translation((x,YC,ZC));m.add(e,'negro')
    for n in range(10):
        T=tr((0,YC,ZC))@rot(-n*math.pi/5,(1,0,0))@tr((0,0,0))@frente(-A)
        m.ext(texto(str(n),140,x,0),0,2.5,'amarillo' if k=='C1' else 'blanco',T)
    out[f'tambor_{k}']=m
if __name__=='__main__':
    import os
    for k,m in out.items():
        if k not in ('peaton','suelo'): continue
        f=D+m.n+'.dae';dae(m,f);q=m.mesh();print(m.n,len(q.faces),q.bounds.round(0).tolist(),os.path.getsize(f)//1024,'KB')
    pickle.dump({m.n:{c:(t.vertices,t.faces) for c,t in m.tris().items()} for k,m in out.items() if k[0]!='_' and k not in ('empaquetado','estanteria') and 'tambor' not in k},open('modelos.pkl','wb'))
