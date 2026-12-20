from style import *
# ---------- Bloch
ex=np.array([-0.46,-0.30]); ey=np.array([1.0,0.0]); ez=np.array([0.0,1.0])
def P(v): v=np.asarray(v,float); return v[...,0,None]*ex+v[...,1,None]*ey+v[...,2,None]*ez
def P1(v): v=np.asarray(v,float); return v[0]*ex+v[1]*ey+v[2]*ez
def sph(th,ph): return np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],-1)
def base(ax):
    t=np.linspace(0,2*np.pi,400)
    # outline circle approx radius 1
    ax.plot(1.0*np.cos(t),1.0*np.sin(t),color=NAVY,lw=1.2)
    e=P(sph(np.full_like(t,np.pi/2),t)); 
    front=(np.cos(t)>-0.0)
    ax.plot(e[:,0],e[:,1],color=NAVY,lw=0.7,ls=(0,(3,2)))
    for v,l,o in [((1.5,0,0),'$x$',(-0.07,-0.07)),((0,1.42,0),'$y$',(0.05,-0.02)),((0,0,1.42),'$z$',(0.04,0.0))]:
        p=P1(v); ax.annotate('',xy=p,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color=GR,lw=0.8)); ax.text(p[0]+o[0],p[1]+o[1],l,fontsize=9,color=GR)
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-2.75,2.35); ax.set_ylim(-1.5,1.62)
fig=plt.figure(figsize=(7.2,3.5))
ax=fig.add_axes([0.0,0.0,0.49,1.0]); base(ax)
th,ph=np.deg2rad(52),np.deg2rad(58)
v=sph(th,ph); p=P1(v)
ax.annotate('',xy=p,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color=OR,lw=2.2,mutation_scale=14))
ax.plot(*p,'o',color=OR,ms=5); ax.text(p[0]+0.08,p[1]+0.04,r'$|\psi\rangle$',fontsize=11,color=OR)
q=P1([v[0],v[1],0]); ax.plot([0,q[0]],[0,q[1]],color=OR,lw=0.8,ls=':'); ax.plot([q[0],p[0]],[q[1],p[1]],color=OR,lw=0.8,ls=':')
a=np.linspace(0,th,30); arc=P(0.42*sph(a,np.full_like(a,ph))); ax.plot(arc[:,0],arc[:,1],color=OR,lw=1); ax.text(0.10,0.50,r'$\theta$',fontsize=10,color=OR)
a=np.linspace(0,ph,30); arc=P(0.40*sph(np.full_like(a,np.pi/2),a)); ax.plot(arc[:,0],arc[:,1],color=OR,lw=1); ax.text(0.05,-0.27,r'$\phi$',fontsize=10,color=OR)
for vv,l,o,ha in [((0,0,1),r'$|g\rangle$'+'（北極）',(-0.10,0.09),'right'),((0,0,-1),r'$|e\rangle$'+'（南極）',(-0.10,-0.16),'right')]:
    pp=P1(vv); ax.plot(*pp,'o',color=NAVY,ms=4); ax.text(pp[0]+o[0],pp[1]+o[1],l,fontsize=9,ha=ha,va='center',color=NAVY)
for vv,l,tp in [((1,0,0),r'$(|g\rangle+|e\rangle)/\sqrt{2}$',(-2.0,-0.20)),((0,1,0),r'$(|g\rangle+i|e\rangle)/\sqrt{2}$',(1.62,-0.50))]:
    pp=P1(vv); ax.plot(*pp,'o',color=NAVY,ms=4)
    ax.annotate(l,xy=pp,xytext=tp,fontsize=8.5,color=NAVY,ha='center',va='center',arrowprops=dict(arrowstyle='-',color=NAVY,lw=0.6,shrinkA=1,shrinkB=3))
ax.text(-2.72,1.58,'(a)',fontsize=10,fontweight='bold',va='top')
ax.text(0.80,-1.32,'赤道上：等しい重みの\n重ね合わせ（経度が位相）',fontsize=7.5,color=GR,linespacing=1.2)
ax=fig.add_axes([0.51,0.0,0.49,1.0]); base(ax); ax.set_xlim(-1.5,3.6)
def arcp(pts,c,lw=2.4):
    pp=P(pts); ax.plot(pp[:,0],pp[:,1],color=c,lw=lw); ax.annotate('',xy=pp[-1],xytext=pp[-4],arrowprops=dict(arrowstyle='-|>',color=c,lw=lw,mutation_scale=13))
a=np.linspace(0.06,np.pi-0.06,60); arcp(sph(a,np.full_like(a,-np.pi/2)),OR)   # X: rotate about x: north->south through -y
a=np.linspace(0.05,np.pi/2-0.05,40); arcp(sph(np.full_like(a,np.pi/2),a),CY)   # S: +x -> +y
a=np.linspace(0.06,np.pi/2-0.08,40); arcp(sph(a,np.zeros_like(a)),PU)        # H: north -> +x
for vv in [(0,0,1),(0,0,-1),(1,0,0),(0,1,0)]:
    pp=P1(vv); ax.plot(*pp,'o',color=NAVY,ms=4)
ax.text(0.05,1.08,r'$|g\rangle$',fontsize=9,color=NAVY); ax.text(0.05,-1.2,r'$|e\rangle$',fontsize=9,color=NAVY)
ax.text(-1.57,1.58,'(b)',fontsize=10,fontweight='bold',va='top')
lx=1.85
for i,(c,t1,t2) in enumerate([(OR,'$X$ゲート','$x$軸周りに180°\n'+r'$|g\rangle \leftrightarrow |e\rangle$'),(PU,'$H$ゲート',r'$|g\rangle \rightarrow (|g\rangle+|e\rangle)/\sqrt{2}$'),(CY,'$S$ゲート','$z$軸周りに90°\n（位相を変える）')]):
    yy=1.05-i*0.78
    ax.plot([lx,lx+0.22],[yy,yy],color=c,lw=2.6); ax.text(lx+0.3,yy,t1,fontsize=9,color=c,va='center',fontweight='bold'); ax.text(lx+0.02,yy-0.14,t2,fontsize=8,va='top',linespacing=1.3)
save(fig,'c109_bloch')

# ---------- energy scales
fig,ax=plt.subplots(figsize=(7.2,4.0)); fig.subplots_adjust(left=0.30,right=0.98,top=0.80,bottom=0.13)
rows=[('交換相互作用 $J$（2量子ビットゲート時）',4e-3,0.4,PU),('スピンを回す速さ（ラビ周波数）',2e-3,4e-2,PU),
      ('ドット間のトンネル結合 $t_c$',5,100,CY),('ゼーマンエネルギー（磁場 0.1〜1 T）',11.6,116,OR),('谷分裂（シリコン特有の準位差）',20,800,CY),
      ('量子ドットの軌道準位の間隔',500,5000,CY),('帯電エネルギー（電子を1個追加）',2000,20000,CY)]
for i,(lab,a,b,c) in enumerate(rows):
    ax.barh(i,b-a,left=a,height=0.5,color=c,alpha=0.85); ax.text(6e-4,i,lab,ha='right',va='center',fontsize=8)
ax.plot([57.9,57.9],[3-0.25,3+0.25],color='k',lw=1.2); ax.text(57.9,3.36,'0.5 T',fontsize=7,ha='center')
yT=len(rows)+0.15
ax.text(6e-4,yT,'熱エネルギー $k_{\\rm B}T$',ha='right',va='center',fontsize=8)
for T,l in [(0.01,'10 mK'),(0.1,'100 mK'),(1,'1 K'),(4,'4 K'),(300,'300 K（室温）')]:
    E=86.17*T; ax.plot(E,yT,'v',color=RD,ms=7); ax.text(E if T<300 else E*1.6,yT+0.36,l,fontsize=7,ha='center' if T<300 else 'right',va='bottom',color=RD,linespacing=1.1)
    ax.plot([E,E],[-0.6,yT-0.2],color=RD,lw=0.5,ls=':',zorder=0)
ax.set_xscale('log'); ax.set_xlim(1e-3,1e5); ax.set_ylim(-0.6,yT+1.25); ax.set_yticks([])
ax.set_xticks([1e-3,1e-2,1e-1,1,10,100,1e3,1e4,1e5]); ax.set_xticklabels(['1 neV','10 neV','0.1 µeV','1 µeV','10 µeV','0.1 meV','1 meV','10 meV','0.1 eV'],fontsize=7.5)
ax.set_xlabel('エネルギー')
s1=ax.secondary_xaxis('top',functions=(lambda e:e*0.2418,lambda f:f/0.2418)); s1.set_xscale('log')
s1.set_xticks([1e-3,1e-2,1e-1,1,10,100,1e3,1e4]); s1.set_xticklabels(['1 MHz','10 MHz','0.1 GHz','1 GHz','10 GHz','100 GHz','1 THz','10 THz'],fontsize=7.5); s1.set_xlabel('周波数に換算（$E=hf$）',fontsize=8.5)
for s in ['left','right']: ax.spines[s].set_visible(False)
ax.grid(True,axis='x',which='major',color=LG,lw=0.4,zorder=0)

save(fig,'c109_energy_scales')
