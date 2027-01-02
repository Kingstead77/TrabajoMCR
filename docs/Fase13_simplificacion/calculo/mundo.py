import sys,re;sys.path.insert(0,'/home/claude/f9')
import numpy as np, model
np.set_printoptions(suppress=True,precision=4,linewidth=160)
def q2R(q):
    w,x,y,z=np.array(q)/np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def R2q(R):
    from scipy.spatial.transform import Rotation as S
    x,y,z,w=S.from_matrix(R).as_quat();q=np.array([w,x,y,z]);return q if q[np.argmax(np.abs(q)>1e-6)]>0 else -q
def leer(f):
    T={}
    for m in re.finditer(r'robtarget (\w+):=\[\[([^\]]+)\],\[([^\]]+)\],\[([^\]]+)\]',open(f).read()):
        M=np.eye(4);M[:3,3]=[float(x)/1000 for x in m[2].split(',')];M[:3,:3]=q2R([float(x) for x in m[3].split(',')]);T[m[1]]=(M,m[4])
    return T
