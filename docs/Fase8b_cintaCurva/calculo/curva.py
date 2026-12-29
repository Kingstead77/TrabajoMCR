# Cinta curva de 90 grados a la derecha + tramo recto de salida. mm. Origen: centro de la entrada, en el suelo; avance +X.
import numpy as np, struct
R=1200.;L=750.;W=1070.;T=40.;TOP=437.;RAIL=460.;RB=255.
def quad(o,a,b,c,d): o+= [(a,b,c),(a,c,d)]
def path(s):            # centro y direccion en longitud de arco s
    A=R*np.pi/2
    if s<=A: t=s/R; return np.array([R*np.sin(t),-R+R*np.cos(t)]),np.array([np.cos(t),-np.sin(t)])
    return np.array([R,-R-(s-A)]),np.array([0.,-1.])
S=R*np.pi/2+L
def P(s,lat,z): c,d=path(s);n=np.array([-d[1],d[0]]);q=c+n*lat;return np.array([q[0],q[1],z])   # lat>0 = lado exterior (izquierda)
def box_path(o,s0,s1,l0,l1,z0,z1,n):
    ss=np.linspace(s0,s1,n+1);ring=lambda s:[P(s,l0,z0),P(s,l1,z0),P(s,l1,z1),P(s,l0,z1)]
    r=[ring(s) for s in ss]
    for a,b in zip(r,r[1:]):
        for k in range(4): quad(o,a[k],a[(k+1)%4],b[(k+1)%4],b[k])
    a,b=r[0],r[-1];quad(o,a[3],a[2],a[1],a[0]);quad(o,*b)
def cone(o,p0,p1,r0,r1,n=16):
    ax=(p1-p0)/np.linalg.norm(p1-p0);u=np.cross(ax,[0,0,1.]) 
    if np.linalg.norm(u)<1e-6:u=np.array([1.,0,0])
    u/=np.linalg.norm(u);v=np.cross(ax,u);an=np.linspace(0,2*np.pi,n,endpoint=False)
    A=[p0+r0*(np.cos(t)*u+np.sin(t)*v) for t in an];B=[p1+r1*(np.cos(t)*u+np.sin(t)*v) for t in an]
    for k in range(n):
        m=(k+1)%n;quad(o,A[k],A[m],B[m],B[k]);o+=[(p0,A[m],A[k]),(p1,B[k],B[m])]
F=[];Ro=[]
A=R*np.pi/2;h=W/2
for sg in(1,-1):
    a,b=(h-T,h) if sg>0 else(-h,-h+T)
    box_path(F,0,A,a,b,RB,RAIL,36);box_path(F,A,S,a,b,RB,RAIL,1)
for s in(20,A,S-60): box_path(F,s,s+40,-h+T,h-T,RB,330,1)      # travesaños bajos: no estorban a la bandeja
for s in(150,A*.55,A+L*.7):
    for sg in(1,-1):
        l=sg*(h+22);box_path(F,s-50,s+50,l-22,l+22,75,300,1)
        q=P(s,l,0);cone(F,q,q+np.array([0,0,18.]),50,50);cone(F,q+np.array([0,0,18.]),q+np.array([0,0,90.]),16,16)
li,lo=-h+T+6,h-T-6
n=10
for k in range(n):
    s=(k+.5)*A/n;ri,ro=26.,26.*(R+lo)/(R+li)
    ro=min(ro,55.);cone(Ro,P(s,li,TOP-ri),P(s,lo,TOP-ro),ri,ro,20)
m=4
for k in range(m):
    s=A+(k+.5)*L/m;cone(Ro,P(s,li,TOP-37.5),P(s,lo,TOP-37.5),37.5,37.5,20)
def stl(o,f):
    with open(f,'wb') as w:
        w.write(b'\0'*80+struct.pack('<I',len(o)))
        for a,b,c in o:
            nn=np.cross(b-a,c-a);l=np.linalg.norm(nn);nn=nn/l if l else nn
            w.write(struct.pack('<12fH',*nn,*a,*b,*c,0))
    v=np.array(o).reshape(-1,3);vol=sum(np.dot(a,np.cross(b,c)) for a,b,c in o)/6
    print(f,len(o),v.min(0).round(1),v.max(0).round(1),'vol',round(vol/1e6,1))
stl(F,'cintaCurva_estructura.stl');stl(Ro,'cintaCurva_rodillos.stl')
# holgura de la bandeja (1100x750, centro 22 mm por dentro) con los laterales
r=R-22;best=9e9
for t in np.linspace(-.8,np.pi/2+.3,400):
    pass
out=np.hypot(r+375,550);inn=r-375
print('esquina exterior',out.round(1),'lateral exterior',R+h-T,'holgura',round(R+h-T-out,1),'| borde interior',inn,'lateral interior',R-h+T,'holgura',inn-(R-h+T))
print('arco',r*np.pi/2,'t',r*np.pi/2/300)
