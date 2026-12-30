import pickle,sys,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
sys.path.insert(0,'.');from lib import C,hexrgb
# rasterizador sencillo con zbuffer
Mo=pickle.load(open('modelos.pkl','rb'))
def ren(nm,eye,at,fov,fn,W=1300,H=800,extra=[]):
    eye,at=np.array(eye,float),np.array(at,float);f=at-eye;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,f);k=W/2/np.tan(np.radians(fov/2))
    I=np.ones((H,W,3))*.93;Z=np.full((H,W),1e12);L=np.array([.35,-.6,.75]);L/=np.linalg.norm(L)
    for n in nm:
        for c,(V,F) in Mo[n].items():
            col=np.array(hexrgb(C[c]));P=V-eye;d=P@f;X=W/2+k*(P@r)/np.maximum(d,1);Y=H/2-k*(P@u)/np.maximum(d,1)
            T=V[F];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12;s=.45+.55*np.abs(N@L)
            for t,q in zip(F,s):
                if d[t].min()<50: continue
                x,y,w=X[t],Y[t],1/d[t];a=max(0,int(x.min()));b=min(W-1,int(x.max())+1);e=max(0,int(y.min()));g=min(H-1,int(y.max())+1)
                if a>b or e>g: continue
                D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
                if abs(D)<1e-9: continue
                xx,yy=np.meshgrid(np.arange(a,b+1),np.arange(e,g+1));l1=((xx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(yy-y[0]))/D;l2=((x[1]-x[0])*(yy-y[0])-(xx-x[0])*(y[1]-y[0]))/D;l0=1-l1-l2
                m=(l0>=-1e-6)&(l1>=-1e-6)&(l2>=-1e-6);z=1/np.maximum(l0*w[0]+l1*w[1]+l2*w[2],1e-12);ZZ=Z[e:g+1,a:b+1];m&=z<ZZ;ZZ[m]=z[m];I[e:g+1,a:b+1][m]=col*q
    plt.imsave(fn,I.clip(0,1))
if __name__=='__main__':
    al=list(Mo)
    ren(al,(5500,-17000,9500),(1200,-1800,0),50,'v1.png');ren(al,(3300,-11500,2300),(3300,-6500,1000),50,'v2.png')
