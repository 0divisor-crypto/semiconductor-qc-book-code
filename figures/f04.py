from style import *
# ---------- Deutsch circuit
fig=plt.figure(figsize=(6.2,2.9)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,62); ax.set_ylim(0,29); ax.axis('off')
y1,y2=22,15
ax.plot([7,57],[y1,y1],color='k',lw=1); ax.plot([7,46],[y2,y2],color='k',lw=1)
ax.text(6,y1,r'$|0\rangle$',ha='right',va='center',fontsize=10); ax.text(6,y2,r'$|1\rangle$',ha='right',va='center',fontsize=10)
ax.text(1.0,y1,'第1',fontsize=7,color=GR,va='center'); ax.text(1.0,y2,'第2',fontsize=7,color=GR,va='center')
def gate(x,y,t,w=4,h=4.2,fc='white'): box(ax,x-w/2,y-h/2,w,h,t,fc=fc,fs=10,r=0.4)
gate(13,y1,'$H$'); gate(13,y2,'$H$')
box(ax,22,y2-3,10,y1-y2+6,'$U_f$',fc=LB,fs=12,r=0.6)
ax.text(27,y2-4.3,'関数 $f$ を1回だけ使う',fontsize=7,color=NAVY,ha='center',va='top')
gate(41,y1,'$H$')
box(ax,49,y1-2.1,5,4.2,'測定',fc='#fdf0e6',fs=8,ec=OR,r=0.4)
ax.plot([57,60],[y1+0.25,y1+0.25],color='k',lw=0.8); ax.plot([57,60],[y1-0.25,y1-0.25],color='k',lw=0.8)
for x,c in [(17.5,GR),(36,GR),(45.5,GR)]:
    ax.plot([x,x],[9.6,26],color=c,lw=0.7,ls=':')
ax.text(17.5,8.8,r'$\frac{|0\rangle+|1\rangle}{\sqrt{2}}$',ha='center',va='top',fontsize=11)
ax.text(36,8.8,r'$\frac{(-1)^{f(0)}|0\rangle+(-1)^{f(1)}|1\rangle}{\sqrt{2}}$',ha='center',va='top',fontsize=11)
ax.text(45.5,8.9,'$f$ が定数 → $|0\\rangle$\n$f$ がバランス → $|1\\rangle$',ha='left',va='top',fontsize=8,linespacing=1.5)
ax.text(1,6.2,'第1量子ビット\nの状態',fontsize=7,color=GR,va='center',linespacing=1.2)
ax.text(17.5,27,'重ね合わせ',fontsize=7.5,color=GR,ha='center'); ax.text(27,27,'値を位相に写す',fontsize=7.5,color=GR,ha='center'); ax.text(41,27,'干渉',fontsize=7.5,color=GR,ha='center')
save(fig,'c109_deutsch')

# ---------- T1 / T2
fig,(a1,a2)=plt.subplots(1,2,figsize=(7.2,2.7)); fig.subplots_adjust(wspace=0.28,left=0.08,right=0.98,bottom=0.18,top=0.88)
t=np.linspace(0,4,300)
a1.plot(t,np.exp(-t),color=OR,lw=2); a1.axhline(np.exp(-1),color=GR,lw=0.6,ls=':'); a1.axvline(1,color=GR,lw=0.6,ls=':')
a1.text(1.08,0.42,'$T_1$ 経過で $1/e$（約37%）',fontsize=7.5,color=GR)
rng=np.random.default_rng(3); ts=np.linspace(0,4,17); a1.plot(ts,np.clip(np.exp(-ts)+rng.normal(0,0.025,ts.size),0,1),'o',color=NAVY,ms=3.5,label='測定点（例）'); a1.legend(fontsize=7,loc='upper right')
a1.set_xlabel('待ち時間 / $T_1$'); a1.set_ylabel('上向きスピンが残る確率'); a1.set_ylim(-0.03,1.05); a1.set_xlim(0,4); panel(a1,'(a)',x=-0.16)
t=np.linspace(0,6,900); T2s=1.0; T2=6.0
env=np.exp(-(t/T2s)**2)
a2.plot(t,0.5+0.5*np.cos(2*np.pi*2.2*t)*env,color=CY,lw=1.1,label='ラムゼー測定')
a2.plot(t,0.5+0.5*env,color=CY,lw=0.8,ls='--'); a2.plot(t,0.5-0.5*env,color=CY,lw=0.8,ls='--')
a2.plot(t,0.5+0.5*np.exp(-(t/T2)**2),color=OR,lw=2,label='スピンエコー')
a2.axhline(0.5,color=GR,lw=0.5,ls=':')
a2.text(1.55,0.66,'$T_2^*$ で減衰',fontsize=7.5,color=CY); a2.text(3.6,0.90,'$T_2$ まで保たれる',fontsize=7.5,color=OR)
a2.set_xlabel('重ね合わせ状態で放置した時間 / $T_2^*$'); a2.set_ylabel('元の状態に戻る確率'); a2.set_ylim(-0.03,1.05); a2.set_xlim(0,6); a2.legend(fontsize=7,loc='lower right',ncol=2); panel(a2,'(b)',x=-0.16)
save(fig,'c109_t1t2')

# ---------- honeycomb
U=1.0; U12=0.22; c=0.18
V=np.linspace(-0.45,2.75,900); V1,V2=np.meshgrid(V,V)
mu1=V1+c*V2; mu2=V2+c*V1
best=None
for n1 in range(4):
    for n2 in range(4):
        E=-mu1*n1-mu2*n2+U/2*n1*(n1-1)+U/2*n2*(n2-1)+U12*n1*n2
        if best is None: best=E.copy(); N1=np.zeros_like(E,int); N2=np.zeros_like(E,int)
        else:
            m=E<best; best[m]=E[m]; N1[m]=n1; N2[m]=n2
Nt=N1+N2
fig,ax=plt.subplots(figsize=(4.6,4.3))
from matplotlib.colors import ListedColormap
cm=ListedColormap(['#f7fbff','#deebf7','#c6dbef','#9ecae1','#6baed6','#4292c6','#2171b5'])
ax.imshow(Nt,origin='lower',extent=[V[0],V[-1],V[0],V[-1]],cmap=cm,vmin=0,vmax=6,interpolation='nearest')
idx=N1*10+N2
ax.contour(V1,V2,Nt,levels=np.arange(0.5,6),colors=[NAVY],linewidths=1.0)
# interdot boundaries: same Nt, different N1
m=np.zeros_like(Nt,bool)
m[:,1:]|=(Nt[:,1:]==Nt[:,:-1])&(N1[:,1:]!=N1[:,:-1]); m[1:,:]|=(Nt[1:,:]==Nt[:-1,:])&(N1[1:,:]!=N1[:-1,:])
yy,xx=np.nonzero(m); ax.plot(V[xx],V[yy],'.',color='white',ms=2.6,zorder=3)
ax.plot(V[xx],V[yy],'.',color=OR,ms=1.0,zorder=4)
for n1 in range(3):
    for n2 in range(3):
        mm=(N1==n1)&(N2==n2)
        if mm.sum()>2500:
            ax.text(V1[mm].mean(),V2[mm].mean(),'(%d,%d)'%(n1,n2),ha='center',va='center',fontsize=9,color='k' if n1+n2<4 else 'white')
ax.set_xlim(-0.4,2.45); ax.set_ylim(-0.4,2.45)
ax.set_xlabel('プランジャーゲート電圧 $V_1$（任意単位）'); ax.set_ylabel('プランジャーゲート電圧 $V_2$（任意単位）')
ax.annotate('ドット間遷移線\n(1,0)↔(0,1)',xy=(0.39,0.39),xytext=(-0.33,1.55),fontsize=7.5,color=OR,arrowprops=dict(arrowstyle='-',color=OR,lw=0.8),va='center',linespacing=1.2) if False else None
ax.set_xticks([0,1,2]); ax.set_yticks([0,1,2])
save(fig,'c109_honeycomb')
