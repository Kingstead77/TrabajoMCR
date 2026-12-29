import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('f9a.py').read())
Mg=F('Reposa');MA=B2@fk(np.radians(PT['Reposa'][1]))
print('salida actual mundo',(MA[:3,3]-Mg[:3,3]).round(4),'normal pieza',R1_[:3,2].round(4))
rep=L('reposabrazos.stl');rep.apply_transform(R1_)
nb={f'rep{k}':(lambda m:(m.apply_transform(part(xR,yR,nR,[3.0232451+.02*(k-1),-4.0432250-.04*(k-1),.5692643+.02*(k-1)])),m)[1])(L('reposabrazos.stl')) for k in range(1,6)}
CS=CollisionManager();CS.add_object('s',Q.fix['stRepo']);CN=cm_of(nb)
garra=tool.copy();garra.apply_transform(Mg)
def dep_(cm,m,v):
    k=m.copy();k.apply_translation(v)
    if cm.in_collision_single(k):
        _,d=cm.in_collision_single(k,return_data=True);return -max(x.depth for x in d)*1000
    return cm.min_distance_single(k)*1000
X,Y,Z=R1_[:3,0],R1_[:3,1],R1_[:3,2]
print('ejes pieza X',X.round(3),'Y',Y.round(3))
def prof(dx,h=(0,.002,.005,.01,.015,.02,.03,.04,.06,.08)):
    return [(int(a*1000),round(dep_(CS,rep,a*(Z+dx*X)),1),round(dep_(CN,rep,a*(Z+dx*X)),1),round(dep_(CS,garra,a*(Z+dx*X)),1),round(dep_(CN,garra,a*(Z+dx*X)),1)) for a in h]
for dx in (-.055,-.06,-.065,-.07,-.075,-.08,-.085):
    p=prof(dx,tuple(np.arange(1,41)/1000)); print(dx,'min soporte',min(x[1] for x in p),'vecinas',min(x[2] for x in p),'garra-sop',min(x[3] for x in p),'garra-vec',min(x[4] for x in p))
    # tramo oblicuo desde h=40 hasta la aproximacion
