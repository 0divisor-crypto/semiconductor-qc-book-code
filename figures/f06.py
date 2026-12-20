from style import *
rng=np.random.default_rng(7)
# ---------- RTN
dt=1e-3; N=2**19; L=2**15; K=N//L
def rtn(tau): 
    fl=rng.random(N)<dt/(2*tau); return 1-2*(np.cumsum(fl)%2).astype(float)
def psd(x):
    X=x[:K*L].reshape(K,L); X=X-X.mean(1,keepdims=True); F=np.fft.rfft(X,axis=1)
    return np.fft.rfftfreq(L,dt)[1:-1], (2*dt/(K*L)*(np.abs(F)**2).sum(0))[1:-1]
def logbin(f,S,n=60):
    e=np.logspace(np.log10(f[0]),np.log10(f[-1]),n); i=np.digitize(f,e); 
    ff=np.array([f[i==k].mean() for k in range(1,n) if (i==k).any()]); SS=np.array([S[i==k].mean() for k in range(1,n) if (i==k).any()]); return ff,SS
tau=0.05; x=rtn(tau)
fig=plt.figure(figsize=(7.2,4.6))
a0=fig.add_axes([0.08,0.72,0.89,0.21]); n=6000; a0.plot(np.arange(n)*dt,x[:n],color=NAVY,lw=0.9,drawstyle='steps-post')
a0.set_xlim(0,n*dt); a0.set_ylim(-1.5,1.5); a0.set_yticks([-1,1]); a0.set_xlabel('時間 (s)',labelpad=1); a0.set_ylabel('信号'); panel(a0,'(a)',x=-0.08,y=1.02)
a1=fig.add_axes([0.08,0.10,0.39,0.46]); f,S=psd(x); ff,SS=logbin(f,S)
a1.loglog(ff,SS,'o',color=NAVY,ms=3,label='シミュレーション'); fl=np.logspace(-1.6,2.7,200); a1.loglog(fl,4*tau/(1+(2*np.pi*fl*tau)**2),color=OR,lw=1.8,label='ローレンツ型の式')
fc=1/(2*np.pi*tau); a1.axvline(fc,color=GR,lw=0.6,ls=':'); a1.text(fc*1.2,0.4,r'$1/(2\pi\tau_c)$',fontsize=7.5,color=GR)
a1.text(0.05,0.33,'平坦',fontsize=7.5,color=GR,transform=a1.transAxes); a1.text(0.80,0.52,r'$\propto 1/f^2$',fontsize=8,color=GR,transform=a1.transAxes)
a1.set_xlabel('周波数 $f$ (Hz)'); a1.set_ylabel('PSD（任意単位）'); a1.legend(fontsize=7,loc='lower left'); a1.set_xlim(0.03,500); a1.set_ylim(1e-5,1); panel(a1,'(b)',x=-0.19,y=1.02)
a2=fig.add_axes([0.58,0.10,0.39,0.46]); M=30; taus=np.logspace(-2,1,M); y=sum(rtn(t) for t in taus)/np.sqrt(M)
f,S=psd(y); ff,SS=logbin(f,S); a2.loglog(ff,SS,'o',color=NAVY,ms=3,label='30個のTLFの和')
for t in taus[::6]: a2.loglog(fl,4*t/(1+(2*np.pi*fl*t)**2)/M,color=OR,lw=0.6,alpha=0.7)
a2.loglog(fl,0.11/fl,color=RD,lw=1.5,ls='--',label=r'$\propto 1/f$')
a2.plot([],[],color=OR,lw=0.6,label='個々のTLF（一部）')
a2.set_xlabel('周波数 $f$ (Hz)'); a2.legend(fontsize=7,loc='lower left'); a2.set_xlim(0.03,500); a2.set_ylim(1e-6,10); panel(a2,'(c)',x=-0.16,y=1.02)
save(fig,'c109_rtn')

# ---------- feedback
fig=plt.figure(figsize=(7.2,2.9))
ax=fig.add_axes([0.0,0.0,0.47,1.0]); ax.set_xlim(0,47); ax.set_ylim(0,29); ax.axis('off')
ax.text(0.5,28,'(a)',fontsize=10,fontweight='bold',va='top')
box(ax,18,18,14,6,'量子ドットと\nセンサ',fc=LB,fs=8,r=0.5)
box(ax,16.5,3,17,6,'積分制御\n$u_{k+1}=u_k-g\\,e_k$',fc='#fdf0e6',ec=OR,fs=8,r=0.5)
ax.add_patch(Circle((8,21),1.5,fc='white',ec=NAVY,lw=1,zorder=3)); ax.text(8,21,'+',ha='center',va='center',fontsize=10,zorder=5)
A=dict(arrowstyle='-|>',color=NAVY,lw=1.1)
ax.annotate('',xy=(6.5,21),xytext=(1,21),arrowprops=dict(arrowstyle='-|>',color=RD,lw=1.1)); ax.text(0.5,22.8,'外乱 $d$\n（ノイズ・ドリフト）',fontsize=7,color=RD,va='bottom',linespacing=1.15)
ax.annotate('',xy=(18,21),xytext=(9.5,21),arrowprops=A)
ax.annotate('',xy=(45,21),xytext=(32,21),arrowprops=A); ax.text(38.5,22,'測定値 $y$',fontsize=7.5,ha='center')
ax.plot([40,40],[21,6],color=NAVY,lw=1.1); ax.annotate('',xy=(33.5,6),xytext=(40,6),arrowprops=A); ax.text(39.3,13.5,'偏差 $e$\n（目標との差）',fontsize=7,va='center',ha='right',linespacing=1.2)
ax.plot([16.5,8],[6,6],color=NAVY,lw=1.1); ax.annotate('',xy=(8,19.5),xytext=(8,6),arrowprops=A); ax.text(7.2,12.5,'補正電圧 $u$\n（ゲートへ）',fontsize=7,ha='right',va='center',linespacing=1.2)
a=fig.add_axes([0.56,0.19,0.42,0.68]); fT=np.logspace(-3,np.log10(0.5),400); z=np.exp(2j*np.pi*fT)
for g,c in [(0.1,GN),(0.3,CY),(1.0,OR),(1.5,RD)]:
    H=(1-1/z)/(1-1/z+g/z); a.loglog(fT,np.abs(H)**2,color=c,lw=1.6,label='$g=%.1f$'%g)
a.axhline(1,color='k',lw=0.6,ls=':'); a.fill_between(fT,1,30,color=RD,alpha=0.06,lw=0); a.fill_between(fT,1e-4,1,color=GN,alpha=0.06,lw=0)
a.text(1.2e-3,4.5,'1より上：ノイズが増える',fontsize=7,color=RD)
a.set_xlim(1e-3,0.5); a.set_ylim(1e-4,30); a.set_xlabel('周波数 × 更新周期（$fT$）'); a.set_ylabel('$|H|^2$'); a.legend(fontsize=7,loc='lower right',handlelength=1.5)
a.text(-0.2,1.04,'(b)',transform=a.transAxes,fontsize=10,fontweight='bold')
save(fig,'c109_feedback')

# ---------- Rabi & chevron
fig=plt.figure(figsize=(7.2,2.8))
a=fig.add_axes([0.07,0.19,0.40,0.68]); t=np.linspace(0,3,600)
for d,c,l in [(0,OR,r'$\Delta=0$（共鳴）'),(1,CY,r'$\Delta=\omega_x/2$'),(2,PU,r'$\Delta=\omega_x$')]:
    a.plot(t,np.sin(np.pi*np.sqrt(1+d*d)*t)**2/(1+d*d),color=c,lw=1.7,label=l)
a.set_xlabel('マイクロ波を当てる時間 / $T_{\\rm R}$'); a.set_ylabel('スピンが反転している確率'); a.set_xlim(0,3); a.set_ylim(0,1.5); a.set_yticks([0,0.5,1]); a.legend(fontsize=7,ncol=3,loc='upper center',columnspacing=0.8,handlelength=1.2)
a.annotate('$\\pi$パルス',xy=(0.5,1.0),xytext=(0.72,1.14),fontsize=7.5,color=OR,arrowprops=dict(arrowstyle='-',color=OR,lw=0.6)); panel(a,'(a)',x=-0.16)
a=fig.add_axes([0.58,0.19,0.33,0.68]); tt=np.linspace(0,3,500); dd=np.linspace(-5,5,401); T,D=np.meshgrid(tt,dd)
Pm=np.sin(np.pi*np.sqrt(1+D*D)*T)**2/(1+D*D)
im=a.imshow(Pm,origin='lower',extent=[0,3,-5,5],aspect='auto',cmap='YlGnBu_r' if False else 'cividis',vmin=0,vmax=1)
a.set_xlabel('マイクロ波を当てる時間 / $T_{\\rm R}$'); a.set_ylabel('離調 $\\Delta$ /（$\\omega_x/2$）')
cb=fig.colorbar(im,cax=fig.add_axes([0.925,0.19,0.015,0.68])); cb.set_label('反転確率',fontsize=8); cb.ax.tick_params(labelsize=7)
panel(a,'(b)',x=-0.2)
save(fig,'c109_rabi')
