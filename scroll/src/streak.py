# 从真实流场算染色线：每个孔不停放墨，周期流里墨线的形状也是周期的，所以能首尾相接地循环
# 墨线会被漩涡越拉越长，所以先密密地放粒子，再按弧长重新取点
import numpy as np
from scipy.ndimage import map_coordinates
PF=91; P=PF/16; F=48; dx=2/24
a=np.fromfile('build/b.bin',np.float32).reshape(-1,120,204,2)[-PF*2:-PF]; a=np.concatenate([a,a[:1]],0)
def vel(x,y,t):
    f=(t*16)%PF; k=int(f); w=f-k; i=np.clip((x+3)/dx,0,202.99); j=np.clip((y+5)/dx,0,118.99); i0=i.astype(int); j0=j.astype(int); fi=(i-i0)[:,None]; fj=(j-j0)[:,None]
    def g(A): return (A[j0,i0]*(1-fi)+A[j0,i0+1]*fi)*(1-fj)+(A[j0+1,i0]*(1-fi)+A[j0+1,i0+1]*fi)*fj
    r=g(a[k])*(1-w)+g(a[k+1])*w; return r[:,0],r[:,1]
ys=np.array([.02,.06,.12,.2,.3,.42,.56,.72,.9,1.12,1.38,1.68,2.02,2.4,2.82,3.28,3.78,4.32]); seeds=np.concatenate([-ys[::-1],ys]); nS=len(seeds)
SUB=14; dt=P/F/7; AM=27.; nr=int(AM/dt)*SUB       # 每一步放 SUB 个粒子
X0=-1.6; X=np.zeros((0,nS)); Y=np.zeros((0,nS)); t=0.; snaps=[]; N=int(np.ceil(AM/dt)); N+=(-N)%(7*F)
for k in range(N+7*F):
    if k>=N and (k-N)%7==0: snaps.append((X.astype(np.float32),Y.astype(np.float32)))
    x,y=X.ravel(),Y.ravel(); m=x<12.5
    if m.any():
        xx,yy=x[m],y[m]; u,v=vel(xx,yy,t); u2,v2=vel(xx+u*dt/2,yy+v*dt/2,t+dt/2); xx=xx+u2*dt; yy=yy+v2*dt; r=np.hypot(xx,yy); q=r<.512; xx=np.where(q,xx/np.maximum(r,1e-6)*.512,xx); yy=np.where(q,yy/np.maximum(r,1e-6)*.512,yy); x=x.copy();y=y.copy();x[m]=xx;y[m]=yy
    X,Y=x.reshape(-1,nS),y.reshape(-1,nS)
    fr=(np.arange(SUB)/SUB)[:, None]*dt; nX=np.full((SUB,nS),X0)+fr*1.0; nY=np.repeat(seeds[None],SUB,0)  # 越早放的走得越远
    X=np.concatenate([nX,X])[:nr]; Y=np.concatenate([nY,Y])[:nr]; t+=dt

# 每一帧单独取线：拉得太散的地方断开（墨在那儿已经淡没了），再按误差精简
import pickle
def rdp(p,e):
    keep=np.zeros(len(p),bool); keep[[0,-1]]=1; st=[(0,len(p)-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        v=p[b]-p[a]; L=np.hypot(*v); q=p[a+1:b]-p[a]; d=np.abs(v[0]*q[:,1]-v[1]*q[:,0])/L if L>1e-9 else np.hypot(q[:,0],q[:,1]); k=d.argmax()
        if d[k]>e: keep[a+1+k]=1; st+=[(a,a+1+k),(a+1+k,b)]
    return p[keep]
out=[]
for X,Y in snaps:
    fr=[]
    for s in range(nS):
        x,y=X[:,s],Y[:,s]; v=x<10.4; d=np.hypot(np.diff(x),np.diff(y)); cut=np.nonzero((d>.22)|~v[1:]|~v[:-1])[0]; segs=[]; a0=0
        for c in list(cut)+[len(x)-1]:
            p=np.stack([x[a0:c+1],y[a0:c+1]],1); a0=c+1
            if len(p)>3 and np.hypot(np.diff(p[:,0]),np.diff(p[:,1])).sum()>.5: segs.append(rdp(p,.007))
        fr.append(segs)
    out.append(fr)
print('每帧点数',[sum(len(g) for l in f for g in l) for f in out[::8]]); pickle.dump((seeds,out),open('../img/streak.pkl','wb'))
