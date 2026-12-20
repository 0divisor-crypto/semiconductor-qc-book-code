from style import *
# ---------- fridge
fig=plt.figure(figsize=(6.9,5.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,69); ax.set_ylim(0,54); ax.axis('off')
st=[('室温','約300 K',46,30,'#fde7d6','—','信号発生器、電圧源、\n室温アンプ、測定用PC'),
    ('50 K段','約50 K',38.5,27,'#fdf0e6','数十 W','（パルスチューブ冷凍機の1段目）'),
    ('4 K段','約4 K',31,24,'#eef2f7','約1 W','極低温アンプ、超伝導マグネット'),
    ('スチル','約1 K',23.5,21,'#e3f1f5','数十 mW',''),
    ('コールドプレート','約0.1 K',16,18,'#d5eaf1','数百 µW',''),
    ('混合室（MC）','約10 mK',8.5,15,'#c3e0ea','10 µW 程度','フィルタ、コールドフィンガー、\nデバイス（量子ドット）')]
cx=24
ax.text(1,53.5,'段の名前・温度',fontsize=8,color=GR,va='top'); ax.text(43,53.5,'冷却能力の目安',fontsize=8,color=GR,va='top'); ax.text(54.5,53.5,'主に置かれるもの',fontsize=8,color=GR,va='top')
for name,T,y,w,col,pw,parts in st:
    ax.add_patch(FancyBboxPatch((cx-w/2,y),w,1.7,boxstyle='round,pad=0,rounding_size=0.3',fc=col,ec=NAVY,lw=1,zorder=3))
    ax.text(1,y+1.5,name,fontsize=8.5,fontweight='bold',color=NAVY,va='center'); ax.text(1,y-0.4,T,fontsize=8,va='center',color=RD)
    ax.text(43,y+0.85,pw,fontsize=8,va='center'); ax.text(54.5,y+0.85,parts,fontsize=6.6,va='center',linespacing=1.25)
# lines: input (attenuators), output (amp), DC
xin,xdc,xout=cx-5.5,cx,cx+5.5
for x,c in [(xin,OR),(xdc,GR),(xout,CY)]:
    ax.plot([x,x],[5.2,47.7],color=c,lw=1.3,zorder=2)
for y in [38.5,31,23.5,16,8.5]:
    ax.add_patch(Rectangle((xin-0.9,y-2.6),1.8,1.7,fc='white',ec=OR,lw=1,zorder=4))
ax.add_patch(Polygon([[xout-1.3,29.2],[xout+1.3,29.2],[xout,27.0]][::-1] if False else [[xout-1.3,27.0],[xout+1.3,27.0],[xout,29.3]],fc='white',ec=CY,lw=1.1,zorder=4))
ax.add_patch(Rectangle((xdc-1.2,6.0),2.4,1.5,fc='white',ec=GR,lw=1,zorder=4)); 
ax.add_patch(FancyBboxPatch((cx-8,2.2),16,3.0,boxstyle='round,pad=0,rounding_size=0.4',fc='#fff7ed',ec=NAVY,lw=1.1,zorder=4)); ax.text(cx,3.7,'デバイス',fontsize=8.5,ha='center',va='center',zorder=5,fontweight='bold')
ax.text(xin,48.2,'入力\n（高周波）',fontsize=6.5,ha='center',va='bottom',color=OR,linespacing=1.1); ax.text(xdc,48.2,'DC\n電圧',fontsize=6.5,ha='center',va='bottom',color=GR,linespacing=1.1); ax.text(xout,48.2,'出力\n（読み出し）',fontsize=6.5,ha='center',va='bottom',color=CY,linespacing=1.1)
ax.annotate('アテネータ\n（信号と雑音を\n少しずつ減衰）',xy=(xin-0.9,21.7),xytext=(9.5,27.3),fontsize=6.5,color=OR,ha='center',va='center',linespacing=1.15,arrowprops=dict(arrowstyle='-',color=OR,lw=0.6))
ax.annotate('極低温\nアンプ',xy=(xout+1.0,28),xytext=(37.2,34.8),fontsize=6.5,color=CY,ha='center',va='center',linespacing=1.15,arrowprops=dict(arrowstyle='-',color=CY,lw=0.6))
ax.annotate('フィルタ',xy=(xdc+1.2,6.7),xytext=(36.5,12.5),fontsize=6.5,color=GR,ha='center',va='center',arrowprops=dict(arrowstyle='-',color=GR,lw=0.6))
ax.annotate('',xy=(41,7),xytext=(41,44),arrowprops=dict(arrowstyle='-|>',color=RD,lw=1)); ax.text(40.4,25.5,'下ほど低温・冷却能力は小さい',rotation=90,fontsize=7,color=RD,ha='right',va='center')
save(fig,'c109_fridge')
