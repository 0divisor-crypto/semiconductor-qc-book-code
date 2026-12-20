import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle, Polygon
# 日本語フォント: Noto Sans CJK JP を探す（見つからなければ環境変数 C109_FONT にフォントファイルのパスを指定）
import os, glob
from pathlib import Path
_cands=[os.environ.get('C109_FONT','')]+glob.glob('/usr/share/fonts/**/NotoSansCJK*.ttc',recursive=True)+glob.glob('/usr/share/fonts/**/NotoSansCJKjp*.otf',recursive=True)+glob.glob(os.path.expanduser('~/Library/Fonts/NotoSansCJK*'))+glob.glob('/Library/Fonts/NotoSansCJK*')+glob.glob('C:/Windows/Fonts/NotoSansCJK*')+glob.glob(os.path.expanduser('~/.fonts/**/NotoSansCJK*'),recursive=True)
_found=[f for f in _cands if f and os.path.exists(f)]
for f in _found: fm.fontManager.addfont(f)
if not _found: print('警告: Noto Sans CJK JP が見つかりません。日本語が表示されない場合は C109_FONT を指定してください。')
plt.rcParams.update({'font.family':'Noto Sans CJK JP','font.size':9,'axes.linewidth':0.8,
 'mathtext.fontset':'dejavusans','pdf.fonttype':42,'axes.unicode_minus':False,
 'xtick.direction':'in','ytick.direction':'in','legend.frameon':False,'savefig.dpi':300})
FIGSCALE=0.85
_of,_os=plt.figure,plt.subplots
def _f(*a,**k):
    if 'figsize' in k: k['figsize']=tuple(FIGSCALE*v for v in k['figsize'])
    return _of(*a,**k)
def _s(*a,**k):
    if 'figsize' in k: k['figsize']=tuple(FIGSCALE*v for v in k['figsize'])
    return _os(*a,**k)
plt.figure,plt.subplots=_f,_s
NAVY='#1f3a5f'; CY='#1b8fa8'; OR='#d9722e'; GR='#6b7280'; LG='#e5e7eb'; PU='#7b5ea7'; GN='#3d8f5f'; RD='#c0392b'; LB='#dbeafe'
OUT=str(Path(__file__).resolve().parent/'out')+'/'
os.makedirs(OUT+'png',exist_ok=True)
def save(fig,name,**kw):
    import cairosvg,io
    plt.rcParams['svg.fonttype']='path'
    buf=io.BytesIO(); fig.savefig(buf,format='svg',bbox_inches='tight',pad_inches=0.03,dpi=300,**kw)
    cairosvg.svg2pdf(bytestring=buf.getvalue(),write_to=OUT+name+'.pdf')
    fig.savefig(OUT+'png/'+name+'.png',bbox_inches='tight',pad_inches=0.03,dpi=400)
    plt.close(fig)
def box(ax,x,y,w,h,text,fc='white',ec=NAVY,fs=8,lw=1,tc='black',bold=False,r=0.02,**kw):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=%g'%r,fc=fc,ec=ec,lw=lw,zorder=kw.pop('zorder',3),**kw))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',zorder=5,fontsize=fs,color=tc,fontweight='bold' if bold else 'normal',linespacing=1.25)
def panel(ax,s,x=-0.02,y=1.04):
    ax.text(x,y,s,transform=ax.transAxes,fontsize=10,fontweight='bold',va='bottom',ha='left')
