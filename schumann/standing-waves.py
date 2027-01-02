# Usage: standing-waves.py wglc_timeseries_30m_daily.nc (writes standing-waves.png beside it)
# Standing waves of the Earth-ionosphere space. Uniform ceiling (no day/night), thin-shell sum, losses after Ishaq & Jones 1977.
import sys,os,numpy as np,h5py,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from numpy.polynomial import legendre as L
H=os.path.dirname(os.path.abspath(__file__)); N=60; a=6.371e6; c=2.998e8
x=np.linspace(-1,1,4001); n=np.arange(N+1); P=L.legvander(x,N)
def nu(f):
    cv=1.64-.1759*np.log(f)+.0179*np.log(f)**2; al=.063*f**.64      # c/V and attenuation in dB/Mm
    kS=2*np.pi*f*a/c*(cv-1j*5.49*al/f); return -.5+np.sqrt(.25+kS**2+0j)
def E(f): v=nu(f); return np.abs(v*(v+1)/f*(P*((2*n+1)/(n*(n+1)-v*(v+1)))).sum(1))**2      # electric power against cos(distance)
fs=np.arange(5,24,.1); tot=np.array([E(f).mean() for f in fs]); pk=[fs[i] for i in range(1,len(fs)-1) if tot[i]>tot[i-1] and tot[i]>tot[i+1]]; print('notes of the model',np.round(pk,1))
d=np.degrees(np.arccos(x))*111.195
for f in pk[:3]:
    e=E(f); m=[i for i in range(1,4000) if e[i]<e[i-1] and e[i]<e[i+1]]; M=e[(d>3000)].max()
    print('%.1f Hz: weak rings at km'%f,[round(d[i]) for i in m],'power there, against the strongest place beyond 3000 km',[round(e[i]/M,3) for i in m], 'Q~%.1f'%(nu(f).real/(2*abs(nu(f).imag))))
# world lightning
h=h5py.File(sys.argv[1]); la,lo=h['lat'][:],h['lon'][:]; n_=h['density'].shape[0]; print(h['density'].shape,h['time'].attrs['units'])
D=np.zeros((len(la),len(lo)))
idx=range(n_-1461,n_,8)
for i in idx: q=h['density'][i]; D+=np.where(np.isfinite(q)&(q>0),q,0)
W=D*np.cos(np.radians(la))[:,None]; k=6; W=W.reshape(len(la)//k,k,len(lo)//k,k).sum((1,3)); La=la.reshape(-1,k).mean(1); Lo=lo.reshape(-1,k).mean(1); W/=W.sum()
gy=np.arange(-88,89,4.); gx=np.arange(-178,180,4.)
F,G=np.meshgrid(np.radians(La),np.radians(Lo),indexing='ij'); u=lambda f,g:np.stack([np.cos(f)*np.cos(g),np.cos(f)*np.sin(g),np.sin(f)],-1)
src=u(F,G).reshape(-1,3); A,B=np.meshgrid(np.radians(gy),np.radians(gx),indexing='ij'); C=(u(A,B).reshape(-1,3)@src.T).clip(-1,1); w=W.ravel()
def world(f,ww): return (np.interp(C,x,E(f))@ww).reshape(len(gy),len(gx))
lst=lambda ut:(ut+np.degrees(G)/15)%24
out={}
for j,f in enumerate(pk[:3]):
    al=world(f,w); i=np.unravel_index(al.argmin(),al.shape); print('%.1f Hz all day: weakest/strongest %.2f, weakest at'%(f,al.min()/al.max()),gy[i[0]],gx[i[1]]); tr=[]
    for ut in range(0,24,2):
        ww=(W*(1+.8*np.cos((lst(ut)-16)/24*2*np.pi))).ravel(); m=world(f,ww/ww.sum()); i=np.unravel_index(m.argmin(),m.shape); tr.append((ut,gy[i[0]],gx[i[1]],round(m.min()/m.max(),2)))
    print(tr); out[j]=al
one=u(np.radians(0.),np.radians(23.)); C1=(u(A,B)@one).clip(-1,1); B_=json.load(open(H+'/../data/borders.json'))
f_,ax=plt.subplots(3,2,figsize=(15,12.6),facecolor='#0d1117')
for j,f in enumerate(pk[:3]):
    for k_,z,t in((0,np.interp(C1,x,E(f)),'one flash in the Congo'),(1,out[j],"all the world's lightning, 4 years")):
        q=ax[j,k_]; z=z/np.percentile(z,98) if k_==0 else z/z.max(); im=q.imshow(z,origin='lower',extent=[-180,180,-90,90],cmap='inferno',vmin=0,vmax=1,interpolation='bilinear')
        for v in B_.values():
            for r in v['rings']: q.plot(*zip(*r),color='#8fb3c9',lw=.4,alpha=.8)
        q.set_xlim(-180,180);q.set_ylim(-88,88);q.axis('off');q.set_title('%.1f Hz: %s'%(f,t),color='w',fontsize=15)
f_.subplots_adjust(.01,.06,.99,.96,.02,.1); f_.text(.5,.02,'Calculated, electric part. Bright: the note is strong. Dark: it is weak. Same ceiling height everywhere, day and night.',color='#aeb9c5',ha='center',fontsize=14)
f_.savefig(H+'/standing-waves.png',dpi=90,facecolor='#0d1117')
