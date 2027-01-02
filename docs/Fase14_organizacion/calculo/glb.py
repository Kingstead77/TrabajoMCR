# Lee la exportacion .glb de RobotStudio: mallas reales y posicion de cada cuerpo en cada instante
import json,struct,numpy as np,trimesh
class G:
    def __init__(s,f):
        b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];s.g=json.loads(b[20:20+n]);s.b=b[28+n:]
        g=s.g;s.N=g['nodes'];s.par={c:i for i,x in enumerate(s.N) for c in x.get('children',[])}
        s.ch={}
        a=g['animations'][0]
        for c in a['channels']:
            sm=a['samplers'][c['sampler']];s.ch.setdefault(c['target']['node'],{})[c['target']['path']]=(s.acc(sm['input']).ravel(),s.acc(sm['output']))
        s.dur=max(v[0][-1] for d in s.ch.values() for v in d.values())
        s.cache={}
    def acc(s,i):
        a=s.g['accessors'][i];bv=s.g['bufferViews'][a['bufferView']];T={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']]
        k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']];o=bv.get('byteOffset',0)+a.get('byteOffset',0);sz=np.dtype(T).itemsize
        st=bv.get('byteStride',0)
        if st and st!=k*sz: return np.array([np.frombuffer(s.b,T,k,o+j*st) for j in range(a['count'])])
        return np.frombuffer(s.b,T,k*a['count'],o).reshape(-1,k)
    def path(s,i):
        p=[]
        while i is not None: p.append(s.N[i].get('name') or '');i=s.par.get(i)
        return antiguo('/'.join(p[::-1][1:]))
    def mesh(s,i):
        V=[];F=[];n=0
        for p in s.g['meshes'][s.N[i]['mesh']]['primitives']:
            if p.get('mode',4)!=4: continue
            v=s.acc(p['attributes']['POSITION']).astype(float);f=(s.acc(p['indices']).ravel() if 'indices' in p else np.arange(len(v))).reshape(-1,3).astype(int)
            V.append(v);F.append(f+n);n+=len(v)
        return trimesh.Trimesh(np.vstack(V),np.vstack(F),process=True) if V else None
    def loc(s,i,t):
        x=s.N[i];c=s.ch.get(i)
        if not c:
            if i in s.cache: return s.cache[i]
        if 'matrix' in x and not c: M=np.array(x['matrix'],float).reshape(4,4).T
        else:
            def ev(p,d):
                if c and p in c: ti,v=c[p];return v[max(0,np.searchsorted(ti,t+1e-6,side='right')-1)].astype(float)
                return np.array(x.get(p,d),float)
            if 'matrix' in x:
                B=np.array(x['matrix'],float).reshape(4,4).T;sc=np.linalg.norm(B[:3,:3],axis=0)
                R=B[:3,:3]/np.where(sc>0,sc,1);T=ev('translation',B[:3,3]);S=ev('scale',sc)
                if c and 'rotation' in c: R=q2R(ev('rotation',None))
            else: T=ev('translation',[0,0,0]);R=q2R(ev('rotation',[0,0,0,1]));S=ev('scale',[1,1,1])
            M=np.eye(4);M[:3,:3]=R*S;M[:3,3]=T
        if not c: s.cache[i]=M
        return M
    def world(s,i,t,m=None):
        # ejes de la estacion (z arriba): la raiz solo gira a y arriba
        if s.par.get(i) is None: return np.eye(4)
        m={} if m is None else m
        if i in m: return m[i]
        m[i]=s.world(s.par[i],t,m)@s.loc(i,t);return m[i]
def q2R(q):
    x,y,z,w=q/np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])

# F14: quita el prefijo de carpeta y traduce los nombres nuevos a los anteriores, para comparar con tomas de fases previas
import re
NOM=(('cinta_tubos','950_4000_h2'),('cinta_montaje','950_4000_h2_3'),('base_robot_tubos','baseRobot'),('base_robot_montaje','baseRobot_2'),('estanteria_tubos','rackTuberiasV2'),('rampa_planchas','stackRespaldos_2'),('pila_cojines','stackCojines_2'),('soporte_reposabrazos','stackReposabrazos_2'),('cambiador_herramienta','cambioHerramienta_2'),('AGV_tubos','Flexley_Mover_AMRP603__01'),('AGV_montaje','Flexley_Mover_AMRP603__01_2'),('valla_1','Fence_2500'),('valla_2','Fence_2500_2'),('bandejaMontaje','bandejaMotaje'))
def antiguo(p):
    p=re.sub(r'^[1-6]_(Zona_Tubos|Zona_Montaje|AGV|Piezas|Seguridad|Decoracion)/','',p)
    for n,o in NOM:
        if p.startswith(n): return o+p[len(n):]
    return p
