# 第零格：名字掉了一个点
from lib import *
WD=1600
import random; random.seed(7)
T=12.83; H=830; G=590; GY=118; X1,X2=420,1004
bg='#111a44'; cream='#f6ecd4'; gold='#ffc53d'
A=contours('serif','尚')
def rest(x,skip=()): return ''.join(cd(c,x,GY,G) for i,c in enumerate(A) if i not in skip)
dot=A[2]; dx,dy=X2+.745*G,GY+.165*G       # 右边那个点的中心
dotd=cd(dot,X2-dx,GY-dy,G)
# 点：先抖两下，松开，磕在横折的肩上，弹起来，再一路掉出去
sx,sy=850,GY+.225*G    # 肩膀
D=[(0,tr(0,0,0)),(1.5,tr(0,0,0),'ease-in-out'),(1.58,tr(0,0,-9),'ease-in-out'),(1.72,tr(0,0,10),'ease-in-out'),(1.86,tr(0,0,-7),'ease-in-out'),(1.98,tr(0,0,5),'ease-in-out'),(2.1,tr(0,0,0)),(2.42,tr(2,3,16),'ease-in-out'),(2.58,tr(4,6,28),FALL),(2.78,tr(34,-34,120),'linear')]
# 抛物线自己采样
g=1500.; x0,y0,t0=dx+4,dy+6,2.55; vx,vy=28,-430
P=[]; t=0
while True:
    x=x0+vx*t; y=y0+vy*t+.5*g*t*t; P.append((t0+t,x,y)); 
    if y>H+160: break
    t+=.05
xe=P[-1][1]
fly=[(p[0],tr(p[1]-dx,p[2]-dy,28+(p[0]-t0)*250),'linear') for p in P]
D=[d for d in D if d[0]<t0]+fly
tout=P[-1][0]
star=[(0,tr(P[0][1],P[0][2],0,.2)+';opacity:0','linear'),(t0+.12,tr(P[2][1],P[2][2],0,.2)+';opacity:0','linear')]
for i,p in enumerate(P[3:],3): star.append((p[0],tr(p[1],p[2],(p[0]-t0)*160,min(1.,.35+.16*(i-3)))+';opacity:1','linear'))
star.append((tout+.01,tr(P[-1][1],P[-1][2],0,1)+';opacity:0'))
dotop=[(0,'opacity:1'),(t0+.12,'opacity:1','linear'),(t0+.3,'opacity:0'),(T-.9,'opacity:0'),(T-.899,'opacity:0'),(T,'opacity:0')]
# 尾迹：一根线，跟着抛物线长出来
path='M'+'L'.join(f'{n(p[1])} {n(p[2])}' for p in P)
L=sum(((a[1]-b[1])**2+(a[2]-b[2])**2)**.5 for a,b in zip(P,P[1:]))
acc=0;tl=[(0,'stroke-dashoffset:260'),(t0,'stroke-dashoffset:260','linear')]
for a,b in zip(P,P[1:]):
    acc+=((a[1]-b[1])**2+(a[2]-b[2])**2)**.5; tl.append((b[0],f'stroke-dashoffset:{n(260-acc)}','linear'))
tl+= [(tout+.25,f'stroke-dashoffset:{n(-L-10)}'),(T,f'stroke-dashoffset:{n(-L-10)}')]
stars=''
for i in range(22):
    x,y=(random.uniform(560,1580),random.uniform(20,110)) if i<14 else (random.uniform(800,1580),random.uniform(755,820))
    r=random.choice([3,4,5,7]); 
    stars+=f'<path class="tw" style="animation-delay:-{random.uniform(0,4):.1f}s" transform="translate({x:.0f} {y:.0f})" d="{star4(r,.22)}"/>'
arcs=''
for i in range(36):
    r=70+i*41+random.uniform(-8,8); c=2*3.14159*r; k=random.randint(2,4); ds=[]
    for _ in range(k): a=random.uniform(.04,.16)*c; ds+=[a,max(20,c/k-a)]
    arcs+=f'<circle r="{r:.0f}" stroke-dasharray="{" ".join(n(v) for v in ds)}" stroke-dashoffset="{random.uniform(0,c):.0f}" opacity="{random.uniform(.12,.42):.2f}"/>'
css=kf('d',T,D)+kf('do',T,dotop)+kf('s',T,star)+kf('tl',T,tl)+kf('ho',T,[(0,'opacity:0'),(2.7,'opacity:0'),(3.1,'opacity:1'),(T-0.90,'opacity:1'),(T-0.50,'opacity:0')])\
+kf('nb',T,[(0,tr(0,0)),(T-0.90,tr(-10,-430,0,.2)+';opacity:0','ease-in'),(T-0.84,tr(-10,-430,0,1)+';opacity:1',FALL),(T-0.45,tr(0,0,0,1)+';opacity:1'),(T,tr(0,0,0,1)+';opacity:1')])\
+kf('k',T,[(0,tr(0,0)),(T-0.46,tr(0,0),'ease-out'),(T-0.38,tr(0,12),'ease-out'),(T-0.26,tr(0,-6),'ease-in-out'),(T-0.14,tr(0,0)),(T,tr(0,0))])\
+'@keyframes sp{to{transform:rotate(-360deg)}}.sp{animation:sp 420s linear infinite}@keyframes tw{0%,100%{opacity:.9}50%{opacity:.25}}@keyframes ar{0%,100%{transform:translateY(0)}50%{transform:translateY(12px)}}'\
+f'.tw{{fill:{cream};animation:tw 4s infinite ease-in-out}}.a{{animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both}}'\
+'@media (prefers-reduced-motion:reduce){*{animation:none!important}.x{opacity:0}}'
A_=lambda nm:f'class="a" style="animation-name:{nm}"'
body=f'''<rect width="1600" height="{H}" fill="{bg}"/><g transform="translate(260 330)"><g class="sp" fill="none" stroke="#8fa3e8" stroke-width="2.2" stroke-linecap="round">{arcs}</g></g>{stars}
<g fill="{cream}"><path d="{text('arch','SHANGSHANG',56,104,46,6)}"/><path d="{text('serif','独立开发者',56,172,46,4)}"/></g>
<g {A_('k')}><path fill="{cream}" d="{rest(X1)}"/><path fill="{cream}" d="{rest(X2,(2,))}"/>
<path {A_('ho')} fill="none" stroke="{gold}" stroke-width="3" stroke-dasharray="9 8" stroke-linecap="round" transform="translate({n(dx)} {n(dy)})" d="{dotd}"/></g>
<path fill="none" stroke="{gold}" stroke-width="7" stroke-linecap="round" stroke-dasharray="260 9999" {A_('tl')} opacity=".8" d="{path}"/>
<g transform="translate({n(dx)} {n(dy)})"><g {A_('d')}><path {A_('do')} fill="{gold}" d="{dotd}"/></g><g class="a x" style="animation-name:nb"><path class="a" style="animation-name:nv" fill="{gold}" d="{dotd}"/></g></g>
<g class="a x" style="animation-name:s"><path fill="{gold}" d="{star4(58,.2)}" stroke="{bg}" stroke-width="9" paint-order="stroke"/></g>
<g fill="{cream}"><path d="{text('serif','名字掉了',52,520,86,2)}"/><path d="{text('serif','一个点。',52,622,86,2)}"/><path fill="{gold}" d="{text('serif','往下翻，看它掉去哪儿了。',54,768,44,1)}"/></g>'''
css+=kf('nv',T,[(0,'opacity:0'),(T-0.90,'opacity:0','step-end'),(T-0.88,'opacity:1'),(T,'opacity:1')])
svg('00-name-w',H,'尚尚，独立开发者','夜空里的两个大字“尚尚”。第二个字右上角的一点松动了，掉下来变成一颗星，从画面底边掉了出去。',css,body,W=WD)
print('出口 x',xe,'用时',tout)

open('tout_w.txt','w').write(str(tout))
