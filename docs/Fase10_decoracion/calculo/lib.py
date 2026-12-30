# Utilidades para modelar piezas sencillas con color y exportarlas a COLLADA (mm, z arriba)
import numpy as np,trimesh,math
from trimesh.creation import box,cylinder,extrude_polygon,icosphere,capsule
from trimesh.transformations import rotation_matrix as rot,translation_matrix as tr
from shapely.geometry import Polygon,MultiPolygon,Point,box as sbox,LineString
from shapely.ops import unary_union
from shapely import affinity
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
FP=FontProperties(family='DejaVu Sans',weight='bold')
C=dict(suelo='#b9bec2',celda='#cfd3d6',carril='#7d8a94',blanco='#f4f4f2',amarillo='#f2b705',negro='#1c1c1e',azul='#1f6fb2',azulosc='#1b3a5c',rojo='#c8201c',verdeosc='#0f3d1c',ambarosc='#5a3a05',gris='#8b9096',grisosc='#3f454b',grisclaro='#d9dcdf',madera='#b98a53',carton='#c39a6b',cinta='#d8c49c',metal='#a9b0b6',naranja='#ef6a1a',piel='#d9a27c',pantalla='#0c2233',cian='#35c3e8',malla='#2f3336',verde='#46c268')
def hexrgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]
class M:
    def __init__(s,n): s.n=n;s.p={}
    def add(s,m,c): s.p.setdefault(c,[]).append(m);return s
    def box(s,x0,x1,y0,y1,z0,z1,c):
        m=box((x1-x0,y1-y0,z1-z0));m.apply_translation(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));return s.add(m,c)
    def cyl(s,a,b,r,c,n=16):
        return s.add(cylinder(radius=r,segment=np.array([a,b],float),sections=n),c)
    def sph(s,p,r,c,sub=2,esc=(1,1,1)):
        m=icosphere(subdivisions=sub,radius=r);m.apply_scale(esc);m.apply_translation(p);return s.add(m,c)
    def cap(s,a,b,r,c):
        a,b=np.array(a,float),np.array(b,float);s.cyl(a,b,r,c,14);s.sph(a,r,c);return s.sph(b,r,c)
    def ext(s,P,z0,z1,c,T=None):
        for q in (P.geoms if hasattr(P,'geoms') else [P]):
            if not hasattr(q,'exterior') or q.area<1: continue
            m=extrude_polygon(q,z1-z0);m.apply_translation((0,0,z0))
            if T is not None: m.apply_transform(T)
            s.add(m,c)
        return s
    def tris(s): return {c:trimesh.util.concatenate(v) for c,v in s.p.items()}
    def mesh(s): return trimesh.util.concatenate([m for v in s.p.values() for m in v])
def texto(t,h,x=0,y=0,al='c'):
    # poligonos del texto, altura de mayuscula h, centrado en (x,y)
    P=[Polygon(a) for a in TextPath((0,0),t,size=100,prop=FP).to_polygons() if len(a)>3]
    P=[p if p.is_valid else p.buffer(0) for p in P];r=Polygon()
    for p in sorted(P,key=lambda p:-p.area): r=r.symmetric_difference(p)
    hh=TextPath((0,0),'H',size=100,prop=FP).get_extents().height
    r=affinity.scale(r,h/hh,h/hh,origin=(0,0));a=r.bounds
    dx={'c':(a[0]+a[2])/2,'l':a[0],'r':a[2]}[al]
    return affinity.translate(r,x-dx,y-h/2)
def frente(y): # lleva (x,z) del plano a una pared que mira hacia -Y; el grosor sale hacia fuera
    T=np.array([[1,0,0,0],[0,0,-1,y],[0,1,0,0],[0,0,0,1]],float);return T
def dae(m,f):
    e=[];g=[];im=[];eff=[];mats=[];tri=[]
    src=[];
    for k,(c,t) in enumerate(m.tris().items()):
        r=hexrgb(C[c]);eff.append(f'<effect id="e_{c}"><profile_COMMON><technique sid="common"><phong><emission><color>0 0 0 1</color></emission><ambient><color>{r[0]*.3:.3f} {r[1]*.3:.3f} {r[2]*.3:.3f} 1</color></ambient><diffuse><color>{r[0]:.4f} {r[1]:.4f} {r[2]:.4f} 1</color></diffuse><specular><color>0.1 0.1 0.1 1</color></specular><shininess><float>10</float></shininess></phong></technique></profile_COMMON></effect>')
        mats.append(f'<material id="m_{c}" name="{c}"><instance_effect url="#e_{c}"/></material>')
        V=t.triangles.reshape(-1,3);N=np.repeat(t.face_normals,3,0);i=f'g{k}'
        L=lambda n,A:f'<source id="{i}-{n}"><float_array id="{i}-{n}-a" count="{A.size}">'+' '.join(f'{x:.4g}' if n=='n' else f'{x:.3f}' for x in A.ravel())+f'</float_array><technique_common><accessor source="#{i}-{n}-a" count="{len(A)}" stride="3"><param name="X" type="float"/><param name="Y" type="float"/><param name="Z" type="float"/></accessor></technique_common></source>'
        g.append(f'<geometry id="{i}" name="{c}"><mesh>{L("p",V)}{L("n",N)}<vertices id="{i}-v"><input semantic="POSITION" source="#{i}-p"/></vertices><triangles count="{len(V)//3}" material="mat"><input semantic="VERTEX" source="#{i}-v" offset="0"/><input semantic="NORMAL" source="#{i}-n" offset="0"/><p>'+' '.join(map(str,range(len(V))))+'</p></triangles></mesh></geometry>')
        im.append(f'<instance_geometry url="#{i}"><bind_material><technique_common><instance_material symbol="mat" target="#m_{c}"/></technique_common></bind_material></instance_geometry>')
    open(f,'w').write('<?xml version="1.0" encoding="utf-8"?><COLLADA xmlns="http://www.collada.org/2005/11/COLLADASchema" version="1.4.1"><asset><created>2026-12-30T00:00:00</created><modified>2026-12-30T00:00:00</modified><unit name="millimeter" meter="0.001"/><up_axis>Z_UP</up_axis></asset><library_effects>'+''.join(eff)+'</library_effects><library_materials>'+''.join(mats)+'</library_materials><library_geometries>'+''.join(g)+f'</library_geometries><library_visual_scenes><visual_scene id="s"><node id="n" name="{m.n}">'+''.join(im)+'</node></visual_scene></library_visual_scenes><scene><instance_visual_scene url="#s"/></scene></COLLADA>')
