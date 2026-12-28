import sys; sys.argv=['x','.08']
import seqm2 as Q
from seqm2 import *
PT0,VIA0,H2=pickle.load(open('m2.pkl','rb'))
PLATO=.0275
ven7=ven.copy(); ven7.apply_translation([0,0,PLATO]); ven7=trimesh.util.concatenate([ven7,(lambda m:(m.apply_translation([0,0,PLATO/2]),m)[1])(trimesh.creation.cylinder(radius=.025,height=PLATO))])
LV=.1205+PLATO
# soporte: posiciones apoyadas
YV,YG,Z0=-3.1093,-3.6590,.9455
XV,XG=3.3095,3.297
def cam(x,y,c): return tcp([1,0,0],[0,c,0],[x,y,Z0],(0,0,0))
print('soporte',sc2['cambiador'].bounds.round(4))
# choque de la herramienta aparcada
from trimesh.collision import CollisionManager
C=cm_of({'camb':sc2['cambiador']})
for nm,m,x,y in (('ventosa',ven7,XV,YV),('garra',tool,XG,YG)):
    for c in (1,-1):
        g=m.copy();g.apply_transform(cam(x,y,c)); print(nm,c,'choca' if C.in_collision_single(g) else 'libre', 'dist %.1f mm'%(1000*C.min_distance_single(g)))
    fl=cyl(.0315,cam(x,y,1)[:3,3],cam(x,y,1)[:3,3]-np.array([.0112,0,0])); print('  brida','choca' if C.in_collision_single(fl) else 'libre %.1f mm'%(1000*C.min_distance_single(fl)))
