# 第二格：一片屋檐，星星每砸一下，底下的零件换一次，天气跟着换。字形来自《雨》那张网页
from lib import *
import json,math,random; random.seed(5)
J=json.load(open('glyphs.json'))
T=8.8; H=940; G=760; GX=44; GY=182
def polys(x):   # 把任意嵌套的零件摊平成一串 path
    if isinstance(x,list) and x and isinstance(x[0],list) and x[0] and x[0][0]=='M': return [x]
    r=[]
    if isinstance(x,list):
        for y in x:
            if isinstance(y,list): r+=polys(y)
    return r
def pd(c): 
    r=''
    for q in c: r+=q[0]+' '.join(n((GX if i%2==0 else GY)+v*G) for i,v in enumerate(q[1:]))
    return r+'Z'
def D(x): return ''.join(pd(c) for c in polys(x))
roof=J['雪']['roof']
yu=J['雨']['roof']

K='#0b0b0c'; TOP=GY+.05*G; R=50; hy=TOP-R+6
hits=[(1.0,170),(2.4,235),(3.8,300),(5.2,365),(6.6,424)]
ST=[('雪','xuě','#2440ff','#ffffff'),('雷','léi','#ffd400',K),('霜','shuāng','#ff5a1f','#ffffff'),('霞','xiá','#ff917c','#c3093a'),('霖','lín','#84d8f6',K)]
SM='cubic-bezier(.2,.8,.2,1)'
css='';A=lambda nm,x='':f'class="a {x}" style="animation-name:{nm}"'
def weather(c):
    if c=='雪':
        P=[(random.uniform(10,1590),random.uniform(0,H),random.uniform(5,14)) for _ in range(64)]
        return '<g class="sn"><path fill="#8c9dff" d="'+''.join(f'M{n(x-r)} {n(y+o)}a{n(r)} {n(r)} 0 1 0 {n(2*r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2*r)} 0' for x,y,r in P for o in(0,-H))+'"/></g>'
    if c=='雷': return f'<path {A("bolt","x")} fill="#fff" d="M1010 -20L560 470H760L470 960L960 390H770L1170 -20Z"/><rect {A("fl","x")} width="1600" height="{H}" fill="#fff"/>'
    if c=='霜':
        r=''
        for i,(x,y,z,a) in enumerate(((650,95,80,10),(862,890,70,0),(1555,890,95,20),(1570,330,70,12),(424,560,200,5))):
            b=''.join(f'<g transform="rotate({k*60})"><path d="M0 0V{-z}M0 {n(-z*.38)}l{n(z*.2)} {n(-z*.16)}M0 {n(-z*.38)}l{n(-z*.2)} {n(-z*.16)}M0 {n(-z*.62)}l{n(z*.17)} {n(-z*.14)}M0 {n(-z*.62)}l{n(-z*.17)} {n(-z*.14)}"/></g>' for k in range(6))
            r+=f'<g transform="translate({x} {y}) rotate({a})"><g {A("fr%d"%i)}>{b}</g></g>'
        return f'<g fill="none" stroke="#ffd3bd" stroke-width="7" stroke-linecap="round">{r}</g>'
    if c=='霞': return f'<circle {A("sun")} cx="1010" cy="420" r="270" fill="#fff1d6"/><path fill="#ff7768" d="M0 560H1600V680H0Z"/><path fill="#f9606a" d="M0 680H1600V790H0Z"/><path fill="#e8486a" d="M0 790H1600V{H}H0Z"/>'
    if c=='霖':
        P=[(random.uniform(-60,1700),random.uniform(0,H),random.uniform(50,130)) for _ in range(100)]
        return '<g class="rn"><path stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" d="'+''.join(f'M{n(x-o*.12)} {n(y+o)}l{n(-l*.12)} {n(l)}' for x,y,l in P for o in(0,-H))+'"/></g>'
def part(c,col,i,still=False):  # 先是最细的笔画，描粗，再换成最粗的
    H_=''.join(pd(q) for h,_ in J[c]['part'] for q in polys(h)); T_=''.join(pd(q) for _,t in J[c]['part'] for q in polys(t))
    if still: return f'<path fill="{col}" d="{H_}"/>'
    return f'<path {A(f"t{i}")} fill="{col}" stroke="{col}" d="{T_}"/><path {A(f"h{i}")} fill="{col}" d="{H_}"/>'
py=lambda p,col:f'<path fill="{col}" d="{text("arch",p,900,236,170)}"/>'
def grp(i,bgonly=False):
    global css
    c,p,bg,col=ST[i]; t,x=hits[i]
    css+=kf(f'v{i}',T,[(0,'visibility:hidden','step-end'),(t,'visibility:visible','step-end'),(T-.001,'visibility:visible')])
    css+=kf(f'o{i}',T,[(0,tr(x,TOP,s=0)),(t,tr(x,TOP,s=0),'cubic-bezier(.3,.5,.4,1)'),(t+.42,tr(x,TOP,s=1))])
    css+=kf(f'w{i}',T,[(0,'opacity:0'),(t+.2,'opacity:0'),(t+.42,'opacity:1')])
    css+=kf(f'p{i}',T,[(0,tr(0,-70)+';opacity:0'),(t+.06,tr(0,-70)+';opacity:0',SM),(t+.12,tr(0,-50)+';opacity:1',SM),(t+.42,tr(0,10)+';opacity:1','ease-in-out'),(t+.56,tr(0,0)+';opacity:1')])
    css+=kf(f't{i}',T,[(0,'stroke-width:0;opacity:1'),(t+.14,'stroke-width:0;opacity:1','cubic-bezier(.5,0,.3,1)'),(t+.44,'stroke-width:58px;opacity:1','step-end'),(t+.46,'stroke-width:58px;opacity:0')])+kf(f'h{i}',T,[(0,'opacity:0'),(t+.36,'opacity:0'),(t+.45,'opacity:1')])
    back=f'<circle r="1800" fill="{bg}" {A(f"o{i}")}/><g {A(f"w{i}")}>{weather(c)}{py(p,"#fff" if c in "雪霜" else K)}</g>'
    pt=f'<g {A(f"p{i}")}>{part(c,col,i)}</g>'
    return f'<g {A(f"v{i}","x")}>{back}</g>',f'<g {A(f"v{i}","x")}>{pt}</g>'
random.seed(9); lin=weather('霖'); 
base=f'<rect width="1600" height="{H}" fill="{ST[4][2]}"/>{lin}{py("lín",K)}{part("霖",K,0,True)}'
g=[grp(i) for i in range(4)]
random.seed(9); g4=grp(4)
css+=kf('bolt',T,[(0,'opacity:0'),(2.62,'opacity:0','step-end'),(2.64,'opacity:1','step-end'),(2.72,'opacity:0','step-end'),(2.8,'opacity:1','linear'),(3.5,'opacity:1','linear'),(3.8,'opacity:.0')])
css+=kf('fl',T,[(0,'opacity:0'),(2.62,'opacity:0','step-end'),(2.64,'opacity:.9','step-end'),(2.72,'opacity:0','step-end'),(2.8,'opacity:.7','linear'),(3.0,'opacity:0')])
for i in range(5): css+=kf(f'fr{i}',T,[(0,tr(0,0,-40,0)),(4.0+i*.09,tr(0,0,-40,0),SM),(4.7+i*.09,tr(0,0,0,1))])
css+=kf('sun',T,[(0,tr(0,-120)),(5.2,tr(0,-120),'linear'),(6.8,tr(0,130))])
# 屋檐：砸一下沉一下
rk=[(0,tr(0,0))]
for t,x in hits: rk+=[(t,tr(0,0),'ease-out'),(t+.07,tr(0,22),'ease-out'),(t+.2,tr(0,-9),'ease-in-out'),(t+.34,tr(0,3),'ease-in-out'),(t+.45,tr(0,0))]
css+=kf('rf',T,rk)
# 四个点溅起来
for q,k in enumerate(('l1','l2','r1','r2')):
    dk=[(0,tr(0,0))]
    for t,x in hits: dk+=[(t+.03,tr(0,0),RISE),(t+.17,tr(0,-26-8*(q%2)),FALL),(t+.33,tr(0,0))]
    css+=kf(k,T,dk)
# 星星
sk=[(0,tr(120,-90,0),FALL)]
rot=0
for j,(t,x) in enumerate(hits):
    rot+=180; sk.append((t,tr(x,hy,rot),RISE))
    x2=hits[j+1][1] if j<4 else 500; up=.7 if j<4 else .5; rot+=90; sk.append((t+up,tr((x+x2)/2,hy-140 if j<4 else hy-110,rot),FALL))
tf=hits[-1][0]+.5
# 按 x 匀速：上升和下落两段各走一半，竖直方向用抛物线缓动
front=sk[:-1]+[(tf-.001,tr(424,hy-140,rot)),(tf,tr(424,-300,rot)),(T,tr(424,-300,rot))]
back=[(0,tr(424,-300,rot)),(tf-.001,tr(424,-300,rot),'step-end'),(tf,tr(424,hy-140,rot),FALL),(tf+1.35,tr(424,H+90,rot+300)),(T,tr(424,H+90,rot+300))]
css+=kf('sf',T,front)+kf('sb',T,back)
stp=f'<path d="{star4(R+8,.24)}" fill="#ffc53d" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>'
roofs=''.join(f'<path {A(k) if k in("l1","l2","r1","r2") else ""} d="{"".join(pd(q) for q in polys(v[0]))}"/>' for k,v in roof.items())
css+=f'.a{{animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both}}@keyframes sn{{to{{transform:translateY({H}px)}}}}@keyframes rn{{to{{transform:translate(-{n(H*.12)}px,{H}px)}}}}.sn{{animation:sn 6s linear infinite}}.rn{{animation:rn 1.1s linear infinite}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.x{{visibility:hidden}}}}'
qk=[(0,'fill:'+K)]
for i,(t,x) in enumerate(hits):
    c='#fff' if i in(0,2) else K; p=qk[-1][1]; qk+=[(t+.3,p),(t+.42,'fill:'+c)]
css+=kf('qc',T,qk)
q=text('hei','一个字，',900,480,150,0)+text('hei','能下几种',900,662,150,0)+text('hei','天气？',900,844,150,0)
body=base+''.join(a+b for a,b in g)+g4[0]+f'<g class="x"><g {A("sb")}>{stp}</g></g>'+g4[1]+f'<g fill="{K}" {A("rf")}>{roofs}</g><path {A("qc")} d="{q}"/><g {A("sf","x")}>{stp}</g>'
svg('02-pages-w',H,'一个字，能下几种天气？','巨大的雨字头像一片屋檐。星星在上面弹了五下，每弹一下，底下的零件就换一次：雪、雷、霜、霞、霖，整张图的颜色和天气跟着变。',css,body,W=1600)
