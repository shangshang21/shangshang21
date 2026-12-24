# 长卷的公用零件：文字转轮廓、关键帧、打包 SVG
import base64, io, functools
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os
W=os.environ.get('FONTS','fonts')+'/'   # 字体都是 OFL 授权，自己下载后放进这个文件夹
FONT={'serif':(W+'NotoSerifSC.ttf',900),'serifm':(W+'NotoSerifSC.ttf',600),'hei':(W+'NotoSansSC.ttf',900),'heim':(W+'NotoSansSC.ttf',700),
'ma':(W+'MaShanZheng-Regular.ttf',0),'pixel':(W+'FusionPixel12.woff2',0),'le':(W+'ZCOOLKuaiLe-Regular.ttf',0),'neon':(W+'Neon.ttf',0),
'kai':(W+'LXGWWenKai-Medium.ttf',0),'fang':(W+'ZhuqueFS.ttf',0),'wd':(W+'WDXL.ttf',0),'xw':(W+'XiaoWei.ttf',0),'marker':(W+'Marker.ttf',0),
'arch':(W+'Archivo.ttf',800),'smiley':(W+'Smiley.ttf',0)}
@functools.lru_cache(None)
def font(k):
    p,w=FONT[k]; t=TTFont(p)
    if 'fvar' in t:
        ax={a.axisTag:a.defaultValue for a in t['fvar'].axes}; ax['wght']=w
        t=instancer.instantiateVariableFont(t,ax)
    return t,t.getGlyphSet(),t.getBestCmap(),t['head'].unitsPerEm
def n(v): s=f'{v:.1f}'; return s[:-2] if s.endswith('.0') else s
def glyph(k,ch,x,y,size):       # 基线在 y；返回 path d 和字宽
    t,gs,cm,u=font(k); g=gs[cm[ord(ch)]]; p=SVGPathPen(gs,ntos=n); s=size/u; g.draw(TransformPen(p,(s,0,0,-s,x,y))); return p.getCommands(),g.width*s
def text(k,s,x,y,size,ls=0,anchor=0):
    d=[];X=0
    ws=[glyph(k,c,0,0,size)[1] for c in s]; tot=sum(ws)+ls*(len(s)-1); X=x-anchor*tot
    for c,w in zip(s,ws):
        if c!=' ': d.append(glyph(k,c,X,y,size)[0])
        X+=w+ls
    return ''.join(d)
def contours(k,ch):             # 每个轮廓单独拿出来，坐标 0..1，y 向下
    t,gs,cm,u=font(k); p=DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(p); out=[];cur=[]
    for op,a in p.value:
        cur.append((op,[(x/u,.88-y/u) for x,y in a]))
        if op in('closePath','endPath'): out.append(cur);cur=[]
    return out
def cd(c,x,y,s,f=n):
    r=''
    P=lambda p:f(x+p[0]*s)+' '+f(y+p[1]*s)
    for op,a in c:
        if op=='moveTo': r+='M'+P(a[0]); last=a[0]
        elif op=='lineTo': r+='L'+P(a[0]); last=a[0]
        elif op=='curveTo': r+='C'+' '.join(map(P,a)); last=a[-1]
        elif op=='qCurveTo':
            for i in range(len(a)-1):
                e=a[-1] if i==len(a)-2 else ((a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2); r+='Q'+P(a[i])+' '+P(e)
            last=a[-1]
        else: r+='Z'
    return r
def kf(name,T,ks):              # ks: [(秒, 'css', 可选 easing)]
    r=f'@keyframes {name}{{'
    ks=sorted(ks,key=lambda k:k[0])
    if ks[0][0]>0: ks=[(0,)+tuple(ks[0][1:2])]+ks
    if ks[-1][0]<T: ks=ks+[(T,ks[-1][1])]
    for k in ks: r+=f'{k[0]/T*100:.2f}%{{{k[1]}'+(f';animation-timing-function:{k[2]}' if len(k)>2 else '')+'}'
    return r+'}'
FALL='cubic-bezier(.33,0,.67,.33)'; RISE='cubic-bezier(.33,.67,.67,1)'
def tr(x=0,y=0,r=None,s=None): return f'transform:translate({n(x)}px,{n(y)}px)'+(f' rotate({n(r)}deg)' if r is not None else '')+(f' scale({s})' if s is not None else '')
def b64(im,q=76,**k): b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6,**k); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def star4(r,k=.16): # 四角星
    a=r*k; return f'M0 {n(-r)}C{n(a*.5)} {n(-a*1.4)} {n(a*1.4)} {n(-a*.5)} {n(r)} 0C{n(a*1.4)} {n(a*.5)} {n(a*.5)} {n(a*1.4)} 0 {n(r)}C{n(-a*.5)} {n(a*1.4)} {n(-a*1.4)} {n(a*.5)} {n(-r)} 0C{n(-a*1.4)} {n(-a*.5)} {n(-a*.5)} {n(-a*1.4)} 0 {n(-r)}Z'
def svg(name,H,title,desc,css,body,defs='',W=1000):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"><title>{title}</title><desc>{desc}</desc><style>{css}</style><defs>{defs}</defs>{body}</svg>'
    open(f'../out/{name}.svg','w').write(s)
    import gzip; print(name,len(s)//1024,'KB  压缩后',len(gzip.compress(s.encode()))//1024,'KB')
