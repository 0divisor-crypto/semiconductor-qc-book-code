from style import *
rng=np.random.default_rng(11)
# ---------- exchange
fig=plt.figure(figsize=(7.2,3.0))
ax=fig.add_axes([0.0,0.0,0.52,1.0]); ax.set_xlim(0,52); ax.set_ylim(0,30); ax.axis('off'); ax.text(0.5,29.3,'(a)',fontsize=10,fontweight='bold',va='top')
lev={'↑↑':24,'↑↓':16.5,'↓↑':12.5,'↓↓':5}; sh=2.6
ax.text(14,27.6,'$J=0$',ha='center',fontsize=9,fontweight='bold'); ax.text(36,27.6,'$J$ をオン',ha='center',fontsize=9,fontweight='bold',color=OR)
for k,y in lev.items():
    ax.plot([8,20],[y,y],color=NAVY,lw=2); ax.text(6.8,y,r'$|%s\rangle$'%(k.replace('↑',r'\uparrow').replace('↓',r'\downarrow')),ha='right',va='center',fontsize=10)
    y2=y-sh if k in ('↑↓','↓↑') else y
    ax.plot([30,42],[y2,y2],color=OR if y2!=y else NAVY,lw=2)
    ax.plot([20,30],[y,y2],color=GR,lw=0.6,ls=':')
    if y2!=y:
        ax.plot([30,42],[y,y],color=NAVY,lw=0.7,ls=(0,(2,2)))
        ax.annotate('',xy=(44,y2),xytext=(44,y),arrowprops=dict(arrowstyle='-|>',color=OR,lw=1)); ax.text(45,(y+y2)/2,'$J/2$',fontsize=8.5,color=OR,va='center')
ax.annotate('',xy=(12,16.3),xytext=(12,12.7),arrowprops=dict(arrowstyle='<|-|>',color=GR,lw=0.8)); ax.text(13,14.5,'$\\Delta E_z$',fontsize=8,color=GR,ha='left',va='center')
ax.text(26,1.2,'反平行の状態だけエネルギーが下がる\n→ 反平行のときだけ位相が余分に進む（CZ）',fontsize=7.5,ha='center',va='center',color=NAVY,linespacing=1.3)
a=fig.add_axes([0.62,0.20,0.36,0.56]); t=np.linspace(0,1.5,400)
a.plot(t,np.cos(np.pi*t)**2,color=NAVY,lw=1.8,label=r'$|\uparrow\downarrow\rangle$'); a.plot(t,np.sin(np.pi*t)**2,color=OR,lw=1.8,label=r'$|\downarrow\uparrow\rangle$')
for x,l in [(0.25,r'$\sqrt{\mathrm{SWAP}}$'),(0.5,'SWAP')]:
    a.axvline(x,color=GR,lw=0.7,ls=':'); a.text(x,1.07,l,fontsize=7.5,ha='center',color=GR)
a.set_xlim(0,1.5); a.set_ylim(0,1.02); a.set_xlabel('$J$ をオンにする時間 /（$h/J$）'); a.set_ylabel('その状態にいる確率'); a.legend(fontsize=8,loc='lower center',bbox_to_anchor=(0.5,1.13),ncol=2,handlelength=1.3,columnspacing=1.5)
a.text(-0.22,1.2,'(b)',transform=a.transAxes,fontsize=10,fontweight='bold')
save(fig,'c109_exchange')

# ---------- Elzerman
fig=plt.figure(figsize=(7.2,2.9))
a=fig.add_axes([0.07,0.19,0.50,0.70]); n=400; t=np.linspace(0,1,n)
def trace(up,tout=None,tin=None,sig=0.16):
    y=np.zeros(n)
    if up: y[(t>tout)&(t<tin)]=1.0
    k=np.exp(-np.arange(0,12)/3.0); k/=k.sum(); y=np.convolve(y,k)[:n]
    nz=np.convolve(rng.normal(0,sig*2.0,n+11),k,'valid'); return y+nz
specs=[(True,0.12,0.38),(True,0.30,0.47),(False,None,None),(False,None,None)]
for i,(up,a_,b_) in enumerate(specs):
    off=(3-i)*1.75; y=trace(up,a_,b_)
    a.plot(t,y+off,color=OR if up else NAVY,lw=0.9)
    a.text(1.02,off+0.25,'上向き' if up else '下向き',fontsize=8,color=OR if up else NAVY,va='center')
    a.axhline(off,color=LG,lw=0.5,zorder=0)
a.annotate('電子が出る',xy=(0.12,5.25+0.55),xytext=(0.02,7.05),fontsize=7,color=GR,arrowprops=dict(arrowstyle='-',color=GR,lw=0.5))
a.annotate('別の電子が入る',xy=(0.38,5.25+0.55),xytext=(0.40,7.05),fontsize=7,color=GR,arrowprops=dict(arrowstyle='-',color=GR,lw=0.5))
a.set_xlim(0,1); a.set_ylim(-0.7,7.6); a.set_yticks([]); a.set_xlabel('読み出しを始めてからの時間（任意単位）'); a.set_ylabel('センサ信号（1回ごとの測定）'); panel(a,'(a)',x=-0.07)
a=fig.add_axes([0.72,0.19,0.26,0.70]); mx_up=[]; mx_dn=[]
for _ in range(2500):
    to=rng.exponential(0.14); ti=to+rng.exponential(0.20)
    mx_up.append(trace(True,to,min(ti,1.2)).max() if to<0.95 else trace(False).max()); mx_dn.append(trace(False).max())
bins=np.linspace(0,1.6,55)
a.hist(mx_dn,bins=bins,color=NAVY,alpha=0.75,label='下向き'); a.hist(mx_up,bins=bins,color=OR,alpha=0.75,label='上向き')
a.axvline(0.56,color='k',lw=1,ls='--'); a.text(0.60,a.get_ylim()[1]*0.60,'しきい値',fontsize=7.5,va='top')
a.set_xlabel('信号の最大値'); a.set_ylabel('回数'); a.set_yticks([]); a.legend(fontsize=7.5,loc='upper right'); panel(a,'(b)',x=-0.12)
save(fig,'c109_elzerman')

# ---------- LZ
fig=plt.figure(figsize=(7.2,2.9))
a=fig.add_axes([0.07,0.19,0.40,0.70]); e=np.linspace(-6,6,400); tc=1
Ep=np.sqrt((e/2)**2+tc**2)
a.plot(e,e/2,color=GR,lw=0.7,ls='--'); a.plot(e,-e/2,color=GR,lw=0.7,ls='--')
a.plot(e,Ep,color=NAVY,lw=2); a.plot(e,-Ep,color=NAVY,lw=2)
a.annotate('',xy=(0,1),xytext=(0,-1),arrowprops=dict(arrowstyle='<|-|>',color=RD,lw=0.9)); a.text(0.3,0,'$2t_c$',fontsize=9,color=RD,va='center')
ee=np.linspace(-5,5,100); 
a.annotate('',xy=(4.6,-np.sqrt(4.6**2/4+1)-0.35),xytext=(-4.6,-np.sqrt(4.6**2/4+1)-0.35),arrowprops=dict(arrowstyle='-|>',color=OR,lw=1.4,connectionstyle='arc3,rad=-0.42'))
a.text(0,-3.85,'ゆっくり：同じ曲線に沿って進む',fontsize=7.5,color=OR,ha='center')
a.annotate('',xy=(3.6,2.25),xytext=(-3.6,-2.25),arrowprops=dict(arrowstyle='-|>',color=CY,lw=1.4,ls=(0,(4,2))))
a.text(0,3.6,'速い：隙間を飛び越える',fontsize=7.5,color=CY,ha='center')
a.set_xlim(-6,6); a.set_ylim(-4.3,4.3); a.set_xticks([0]); a.set_xticklabels(['0']); a.set_yticks([]); a.set_xlabel('デチューニング $\\epsilon$'); a.set_ylabel('エネルギー'); panel(a,'(a)',x=-0.1)
a=fig.add_axes([0.60,0.19,0.38,0.70]); x=np.logspace(-1,2.5,300); a.semilogx(x,np.exp(-2*np.pi/x),color=NAVY,lw=2)
a.set_xlabel('掃引の速さ $\\hbar|v|/t_c^2$'); a.set_ylabel('飛び越える確率 $P_{\\rm LZ}$'); a.set_ylim(-0.03,1.03); a.set_xlim(0.1,300)
a.text(0.13,0.10,'ゆっくり\n（断熱的）',fontsize=7.5,color=OR,linespacing=1.2); a.text(60,0.62,'速い\n（非断熱的）',fontsize=7.5,color=CY,linespacing=1.2,ha='center')
a.axvline(2*np.pi,color=GR,lw=0.6,ls=':'); a.text(2*np.pi*1.25,0.24,'$2\\pi$ のとき $1/e$',fontsize=7,color=GR); panel(a,'(b)',x=-0.2)
save(fig,'c109_lz')

# ---------- syndrome circuit
fig=plt.figure(figsize=(6.6,3.3)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,66); ax.set_ylim(0,33); ax.axis('off')
ys={'q1':29,'q2':24.5,'q3':20,'a1':12.5,'a2':6.5}
for k,y in ys.items():
    ax.plot([8,40 if k[0]=='q' else 33],[y,y],color='k' if k[0]=='q' else CY,lw=1,zorder=2)
ax.text(7,ys['q1'],'データ1',ha='right',va='center',fontsize=8); ax.text(7,ys['q2'],'データ2',ha='right',va='center',fontsize=8); ax.text(7,ys['q3'],'データ3',ha='right',va='center',fontsize=8)
ax.text(7,ys['a1'],'補助 $a_1$：$|0\\rangle$',ha='right',va='center',fontsize=8,color=CY); ax.text(7,ys['a2'],'補助 $a_2$：$|0\\rangle$',ha='right',va='center',fontsize=8,color=CY)
ax.text(-0.3,24.5,r'$\alpha|000\rangle+\beta|111\rangle$',fontsize=7.5,rotation=90,va='center',ha='left',color=GR) if False else None
def cnot(x,c,tg,col=NAVY):
    ax.plot([x,x],[ys[c],ys[tg]-1.1],color=col,lw=1,zorder=3); ax.add_patch(Circle((x,ys[c]),0.55,fc=col,ec=col,zorder=4))
    ax.add_patch(Circle((x,ys[tg]),1.1,fc='white',ec=col,lw=1,zorder=4)); ax.plot([x-1.1,x+1.1],[ys[tg],ys[tg]],color=col,lw=1,zorder=5); ax.plot([x,x],[ys[tg]-1.1,ys[tg]+1.1],color=col,lw=1,zorder=5)
cnot(13,'q1','a1'); cnot(18,'q2','a1'); cnot(23,'q2','a2'); cnot(28,'q3','a2')
for k in ['a1','a2']:
    box(ax,33,ys[k]-2,5.5,4,'測定',fc='#fdf0e6',ec=OR,fs=8,r=0.4)
    ax.plot([38.5,42],[ys[k]+0.25]*2,color='k',lw=0.8); ax.plot([38.5,42],[ys[k]-0.25]*2,color='k',lw=0.8)
ax.text(15.5,2.8,'$Z_1Z_2$ を調べる',fontsize=7.5,ha='center',color=GR); ax.text(25.5,2.8,'$Z_2Z_3$ を調べる',fontsize=7.5,ha='center',color=GR)
ax.plot([11.5,20],[4.3,4.3],color=GR,lw=0.6); ax.plot([21.5,30],[4.3,4.3],color=GR,lw=0.6)
ax.text(40.8,24.5,'（データは測定しない\n → 重ね合わせは保たれる）',fontsize=7,color=GR,va='center',linespacing=1.3)
# table
tx=45.5; ax.text(tx+9.5,16.2,'測定結果と訂正',fontsize=8.5,fontweight='bold',ha='center',color=NAVY)
rows=[('$a_1$','$a_2$','起きた誤り','訂正'),('0','0','なし','何もしない'),('1','0','データ1が反転','データ1に $X$'),('1','1','データ2が反転','データ2に $X$'),('0','1','データ3が反転','データ3に $X$')]
for i,r_ in enumerate(rows):
    y=13.6-i*2.5
    for x,s_,ha in [(tx,r_[0],'center'),(tx+2.6,r_[1],'center'),(tx+4.6,r_[2],'left'),(tx+13.4,r_[3],'left')]:
        ax.text(x,y,s_,fontsize=7.4,ha=ha,va='center',fontweight='bold' if i==0 else 'normal',color=NAVY if i==0 else 'k')
    if i==0: ax.plot([tx-1,tx+20],[y-1.25,y-1.25],color=NAVY,lw=0.8)
save(fig,'c109_syndrome')

# ---------- threshold
fig,ax=plt.subplots(figsize=(4.8,3.3)); p=np.logspace(-4,np.log10(3e-2),300); pth=1e-2
for d,c in [(3,GN),(5,CY),(7,NAVY),(9,PU)]:
    ax.loglog(p,np.minimum(0.1*(p/pth)**((d+1)/2),1),color=c,lw=1.8,label='$d=%d$'%d)
ax.loglog(p,p,color=GR,lw=1,ls='--',label='符号化しない場合\n（$p_{\\rm L}=p$）')
ax.axvline(pth,color=RD,lw=0.9,ls=':'); ax.text(pth*0.93,3e-12,'しきい値 $p_{\\rm th}$',fontsize=8,color=RD,rotation=90,va='bottom',ha='right')
ax.set_xlim(1e-4,3e-2); ax.set_ylim(1e-12,1); ax.set_xlabel('物理誤り率 $p$'); ax.set_ylabel('論理誤り率 $p_{\\rm L}$'); ax.legend(fontsize=7.5,loc='center left',bbox_to_anchor=(1.01,0.5))
ax.annotate('',xy=(2.5e-4,1.5e-9),xytext=(2.5e-4,5e-5),arrowprops=dict(arrowstyle='-|>',color=OR,lw=1.2))
ax.text(1.25e-4,0.2,'しきい値より下では、\n距離 $d$ を増やすほど誤りが減る（矢印）',fontsize=7.5,color=OR,linespacing=1.25,va='center')
ax.grid(True,which='major',color=LG,lw=0.4)
save(fig,'c109_threshold')
