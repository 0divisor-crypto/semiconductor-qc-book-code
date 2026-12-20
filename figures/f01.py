from style import *
fig=plt.figure(figsize=(7.2,6.5)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,90); ax.axis('off')
bands=[('基礎','量子コンピュータを\n学ぶ準備',[(1,'量子コンピュータ\nとは'),(2,'古典コンピュータ\nのしくみと限界'),(3,'数学'),(4,'物理学\n（量子力学・測定）'),(5,'量子回路と\nアルゴリズム')],'#eef2f7'),
 ('デバイス','量子ビットを作る',[(6,'シリコン量子ドットと\nスピン量子ビットの基礎'),(7,'電荷安定図を計算する\n（CIモデル・QArray）')],'#e3f1f5'),
 ('実験','冷やして、\nつないで、測る',[(8,'測定系・設備'),(9,'測定準備'),(10,'デバイス測定'),(11,'ノイズ・ドリフト・\nフィードバック')],'#fdf0e6'),
 ('理論','操作と読み出しを\n式で理解する',[(12,'量子演算の物理\n（1・2量子ビット操作）'),(13,'量子マスター\n方程式'),(14,'初期化・読み出し\nの物理')],'#efeaf6'),
 ('発展','誤り訂正と\nこれから',[(15,'量子誤り訂正'),(16,'研究動向'),(17,'展望\n（ムーアの法則ほか）')],'#e8f3ec')]
routes={'b':(OR,{1,2,3,4,5,6,8,9,10,7}),'e':(CY,{6,8,9,10,11}),'m':(PU,{4,5,12,13,14,15})}
y=88; bh=13.2; gap=1.6; x0=17; W=81
pos={}
for name,sub,chs,col in bands:
    y-=bh
    ax.add_patch(FancyBboxPatch((1,y),98,bh,boxstyle='round,pad=0,rounding_size=1.2',fc=col,ec='none'))
    ax.text(8.5,y+bh*0.62,name,ha='center',va='center',fontsize=12,fontweight='bold',color=NAVY)
    ax.text(8.5,y+bh*0.26,sub,ha='center',va='center',fontsize=6.3,color=GR,linespacing=1.25)
    n=len(chs); bw=(W-(n-1)*1.5)/n
    for i,(num,t) in enumerate(chs):
        bx=x0+i*(bw+1.5); by=y+1.6; hh=bh-3.2
        ax.add_patch(FancyBboxPatch((bx,by),bw,hh,boxstyle='round,pad=0,rounding_size=0.9',fc='white',ec=NAVY,lw=0.9))
        ax.text(bx+1.4,by+hh-1.5,str(num),ha='left',va='top',fontsize=11,fontweight='bold',color=NAVY)
        ax.text(bx+bw/2,by+hh*0.34,t,ha='center',va='center',fontsize=7.4 if n<4 else 6.6,linespacing=1.2)
        k=0
        for key in 'bem':
            c,s=routes[key]
            if num in s:
                ax.add_patch(Circle((bx+bw-1.6-k*2.3,by+hh-1.7),0.85,fc=c,ec='none')); k+=1
        pos[num]=(bx,by,bw,hh)
    y-=gap
    if name!='発展':
        ax.annotate('',xy=(8.5,y-0.1),xytext=(8.5,y+gap+0.1),arrowprops=dict(arrowstyle='-|>',color=GR,lw=1))
# bottom: exercises + bonus + legend
yb=1.2; hb=y-yb+gap-1.0
ax.add_patch(FancyBboxPatch((1,yb),30,hb,boxstyle='round,pad=0,rounding_size=1.2',fc='#f3f4f6',ec='none'))
ax.text(16,yb+hb-2.2,'いつでも',ha='center',va='center',fontsize=9,fontweight='bold',color=NAVY)
ax.add_patch(FancyBboxPatch((2.5,yb+hb*0.36),27,hb*0.28,boxstyle='round,pad=0,rounding_size=0.8',fc='white',ec=NAVY,lw=0.9))
ax.text(4,yb+hb*0.50,'18',fontsize=10,fontweight='bold',color=NAVY,va='center'); ax.text(18,yb+hb*0.50,'演習（解答付き）',fontsize=7.4,ha='center',va='center')
ax.add_patch(FancyBboxPatch((2.5,yb+hb*0.05),27,hb*0.28,boxstyle='round,pad=0,rounding_size=0.8',fc='white',ec=NAVY,lw=0.9))
ax.text(4,yb+hb*0.19,'19',fontsize=10,fontweight='bold',color=NAVY,va='center'); ax.text(18,yb+hb*0.19,'おまけ：AIと量子',fontsize=7.4,ha='center',va='center')
lx=34
ax.text(lx,yb+hb-2.2,'三つの読み方（章の右上の印）',fontsize=9,fontweight='bold',color=NAVY,va='center')
items=[(OR,'初学者向け','1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 10 →（必要に応じて 7）'),
       (CY,'実験装置に興味','6 → 8 → 9 → 10 → 11'),
       (PU,'数式を追いたい','4・5（量子ゲート）→ 12 → 13 → 14 → 15')]
for i,(c,a,b) in enumerate(items):
    yy=yb+hb-6.0-i*3.6
    ax.add_patch(Circle((lx+1.2,yy),1.0,fc=c,ec='none'))
    ax.text(lx+3.4,yy,a,fontsize=8,fontweight='bold',va='center',color=c)
    ax.text(lx+22.5,yy,b,fontsize=7.6,va='center')
save(fig,'c109_roadmap')
