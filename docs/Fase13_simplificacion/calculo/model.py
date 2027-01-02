import numpy as np, trimesh, math, itertools
D='/mnt/user-data/uploads/Trabajo/modelosRobotStudio/'
def fr(X,Y,Z,T):
    M=np.eye(4);M[:3,0]=X;M[:3,1]=Y;M[:3,2]=Z;M[:3,3]=T;return M
def n(v):v=np.array(v,float);return v/np.linalg.norm(v)
B1=fr([-0.999988965575443,0.004697736407619297,0],[-0.004697736407619297,-0.999988965575443,0],[0,0,1],[1.9983583,0.7491930,0.3459027])
B2=fr([0.004118208588697159,-0.999991520143056,0],[0.999991520143056,0.004118208588697159,0],[0,0,1],[2.4021320,-3.2524508,0.3517948])
# IRB1300-7/1.4 (m). d6 se contrasta luego con el VC
H1,A1,A2,A3,L4,D6=.544,.150,.575,.040,.6735,.100
LIM=np.radians([[-180,180],[-95,155],[-210,65],[-230,230],[-130,130],[-400,400]])
def R(ax,q):
    c,s=math.cos(q),math.sin(q)
    return {'x':np.array([[1,0,0],[0,c,-s],[0,s,c]]),'y':np.array([[c,0,s],[0,1,0],[-s,0,c]]),'z':np.array([[c,-s,0],[s,c,0],[0,0,1]])}[ax]
E0=R('y',math.pi/2)  # tool0 en home: z hacia +x base
def fk(q,all=False):
    R1=R('z',q[0]);p2=R1@[A1,0,H1];R2=R1@R('y',q[1]);p3=p2+R2@[0,0,A2];R3=R2@R('y',q[2]);pw=p3+R3@[L4,0,A3]
    R6=R3@R('x',q[3])@R('y',q[4])@R('x',q[5]);M=np.eye(4);M[:3,:3]=R6@E0;M[:3,3]=pw+R6@[D6,0,0]
    return (M,p2,p3,pw) if all else M
def ik(M):
    out=[];z=M[:3,2];pw=M[:3,3]-D6*z;L=math.hypot(A3,L4);ph=math.atan2(A3,L4)
    for q1 in (math.atan2(pw[1],pw[0]),math.atan2(-pw[1],-pw[0])):
        x=pw[0]*math.cos(q1)+pw[1]*math.sin(q1)-A1;zz=pw[2]-H1;r=math.hypot(x,zz)
        c=(r*r-A2*A2-L*L)/(2*A2*L)
        if abs(c)>1: continue
        for s in (1,-1):
            g=s*math.acos(c) # angulo antebrazo respecto a brazo, positivo hacia abajo
            a=math.atan2(x,zz)-math.atan2(L*math.sin(g),A2+L*math.cos(g)); q2=a; q3=g-math.pi/2+ph
            R3=R('z',q1)@R('y',q2+q3);W=R3.T@M[:3,:3]@E0.T
            # W=Rx(q4)Ry(q5)Rx(q6)
            c5=max(-1,min(1,W[0,0]))
            for s5 in (1,-1):
                q5=s5*math.acos(c5)
                if abs(math.sin(q5))<1e-6: q4=0;q6=math.atan2(W[2,1],W[1,1])
                else: q4=math.atan2(W[1,0]/math.sin(q5),-W[2,0]/math.sin(q5));q6=math.atan2(W[0,1]/math.sin(q5),W[0,2]/math.sin(q5))
                q=np.array([q1,q2,q3,q4,q5,q6]);q=(q+np.pi)%(2*np.pi)-np.pi
                if q[2]>LIM[2,1]: q[2]-=2*np.pi
                if np.abs(fk(q)-M).max()>1e-6: continue
                out.append((q,bool((q>=LIM[:,0]).all() and (q<=LIM[:,1]).all())))
    return out
def marg(q): # margen minimo a limites (grados) y singularidad
    return np.degrees(np.minimum(q-LIM[:,0],LIM[:,1]-q)).min()
def reach(M):
    pw=M[:3,3]-D6*M[:3,2];x=math.hypot(pw[0],pw[1])-A1;return math.hypot(x,pw[2]-H1)/(A2+math.hypot(A3,L4))
