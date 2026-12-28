import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('f8a.py').read())
st=Q.fix['stRepo'];rep0=L('reposabrazos.stl');rep0.apply_transform(R1_)
inv=np.linalg.inv(R1_)
s=st.copy();s.apply_transform(inv);r=L('reposabrazos.stl')
print('soporte en ejes del reposabrazos',s.bounds.round(3).tolist(),'rep',r.bounds.round(3).tolist())
v=s.vertices;m=(v[:,0]>-.12)&(v[:,0]<.12)&(v[:,2]>-.06)&(v[:,2]<.12)
print(np.unique(v[m].round(3),axis=0))
C=CollisionManager();C.add_object('s',s)
for h in (0,.005,.01,.02,.03,.04,.05,.06):
    k=r.copy();k.apply_translation([0,0,h]);c,dt=C.in_collision_single(k,return_data=True)
    P_=np.array([x.point for x in dt]) if c else None
    print(h,c, None if P_ is None else (P_.min(0).round(4).tolist(),P_.max(0).round(4).tolist()))
