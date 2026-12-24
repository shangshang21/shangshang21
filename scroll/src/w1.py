# 第一格宽版：九条竖条，像手卷一样从右往左张开
import re
src=open('p1.py').read()
exec(src[:src.index('def band(k)')]); exec(src[src.index('rnd=lambda'):src.index('# —— 时间')])
WD=1600; HD,C,O=176,128,576; BH=724; H=HD+BH
def band(k):
    cx,cy,w=K[k][:3]; im=Image.open(f'../img/raw_{k}.png'); f=im.width/1080; S=max(290/w,288/cx,288/(1080-cx)); GYc=330; x0=cx-288/S; y0=cy-GYc/S
    if y0+BH/S>1920: y0=1920-BH/S
    im=im.resize((749,941),Image.NEAREST if k=='pixel' else Image.LANCZOS,box=(x0*f,y0*f,(x0+576/S)*f,(y0+BH/S)*f)); return im,w*S
t0,per,tr_=.5,1.22,.42; T=t0+per*N+1.35
exec(src[src.index('ease=lambda'):src.index('def ytop')])
def left(i,t):    # 第 i 条右边缘离画面右侧多远
    m,v=op(t); base=C*i
    if i==0: return 0
    if m=='first': return base+(O-C)*v
    return base+(O-C)*(1-min(1,max(0,v-(i-1))))
def opened(i,t): return max(0,min(1,((left(i+1,t) if i<N-1 else 1600)-left(i,t)-C)/(O-C)))
def sr(t):        # 星星离右边多远
    if t<t0+.35: u=t/(t0+.35); return 115+(458-115)*u
    a=t-(t0+.35); e=T-1.35
    if t<e: return 458+a*C/per
    return sr(e-1e-6)+130*(t-e)+90*(t-e)**2
def sy(t):
    e=T-1.35
    if t<t0+.35: u=t/(t0+.35); return -90+(HD+150+90)*(u*.55+u*u*.45)
    a=min(t,e)-(t0+.35); y=HD+150+a*30+26*math.sin(a*2*math.pi/per)
    if t>e: b=t-e; y+=60*b+470*b*b
    return y
ts=set([0,T])
for i in range(N):
    a=t0-.12 if i==0 else t0+per*i
    for q in range(11): ts.add(round(a+tr_*q/10,3))
q=0
while q<T: ts.add(round(q,2)); q+=.12
ts=sorted(x for x in ts if x<=T)
def thin(vals,f): return [(t,f(v),'linear') for j,(t,v) in enumerate(zip(ts,vals)) if j in(0,len(ts)-1) or abs(vals[j-1]-v)>.05 or abs(vals[j+1]-v)>.05]
css='';body='';defs='<clipPath id="all"><path d="M0 0H1600V%dH0Z"/></clipPath>'%H
for i,k in enumerate(order):
    L=[left(i,t) for t in ts]; Oo=[opened(i,t) for t in ts]
    if i: css+=kf(f'b{i}',T,thin(L,lambda v:tr(-v,0)))
    im,gw=band(k); sh=gw*.245+288-64          # 收着的时候，把右边那只眼挪进露出来的 128 里
    sh=576-(288+gw*.245)-64
    css+=kf(f'm{i}',T,thin(Oo,lambda v:tr(sh*(1-v),0)))
    vis=[(t,l) for t,l in zip(ts,L) if -90<sr(t)-l<O+260]
    css+=kf(f's{i}',T,[(t,tr(-(sr(t)-l),sy(t)-HD,24+12*math.sin(t*3)),'linear') for t,l in vis])
    e0,e1=(14,0) if i%2 else (0,14)
    defs+=f'<clipPath id="c{i}"><path d="M{-e0} 0L{-e1} {BH}H{-O-(0 if i==N-1 else 240)}V0Z"/></clipPath>'
    num,role=K[k][3:5]; z=min(30,108/len(role)); 
    lab=f'<g transform="translate({-C+4} {BH-104})"><path d="M0 8L{C-4} 0V104H0Z" fill="#14110d"/><path fill="#fff7e4" d="{text("heim",num,58,48,38,0,.5)}{text("heim",role,58,86,z,0,.5)}"/></g>'
    body+=f'<g'+(f' class="a" style="animation-name:b{i}"' if i else '')+f'><g clip-path="url(#c{i})"><path d="M0 0H{-O-240}V{BH}H0Z" fill="#14110d"/><g class="a" style="animation-name:m{i}"><image x="{-O}" width="{O}" height="{BH}" preserveAspectRatio="none" href="{b64(im,78)}"'+(' style="image-rendering:pixelated"' if k=='pixel' else '')+f'/></g>{lab}<g class="a x" style="animation-name:s{i}"><g transform="scale(.86)">{star(k)}</g></g></g><path d="M{-e0} 0L{-e1} {BH}" stroke="#f3e9d2" stroke-width="9"/></g>'
q1=[('ma','掉',124),('hei','进',106),('pixel','别',114),('kai','的',106),('neon','宇',118),('smiley','宙',114),('serif','，',106),('le','我',114),('neon','会',118),('serif','是',110),('wd','谁',118),('ma','？',124)]
r='';x=48
for f,c,z in q1: d,w=glyph(f,c,x,130,z); r+=f'<path d="{d}"/>'; x+=w+(-30 if c=='，' else 7)
css+=kf('h',T,[(t,tr(WD-sr(t),sy(t),t*120),'linear') for t in ts if sy(t)<HD+160])
DL=float(open('tout_w.txt').read())+.15   # 和第零格同一个节拍：星星从名字里掉出去，这一格才开始
css+=f'.a{{animation-duration:{T:.2f}s;animation-delay:{DL:.2f}s;animation-iteration-count:infinite;animation-fill-mode:both}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.x{{opacity:0}}'+''.join(f'g[style*="name:b{i}"]{{transform:translateX({-C*i}px)}}' for i in range(1,N))+'}'
body=f'<rect width="{WD}" height="{H}" fill="#f3e9d2"/><g fill="#14110d">{r}</g><g class="a x" style="animation-name:h"><path d="{star4(62,.2)}" fill="#ffc53d" stroke="#14110d" stroke-width="7" stroke-linejoin="round"/></g><g transform="translate({WD} {HD})">{body}</g>'
svg('01-films-w',H,'掉进别的宇宙，我会是谁？','九条竖幅从右往左排，是九部短片里同一个戴眼镜的人：水墨、橡皮管动画、像素、剪纸、霓虹、构成主义、包豪斯、浮世绘、立体主义。星星掉进哪一条，那一条就张开，星星也换成那一条的画法。',css,body,defs,W=WD)
