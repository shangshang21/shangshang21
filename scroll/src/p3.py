# 第三格：尾流。每一帧都是从流场里推出来的真墨线，一个周期 48 帧，首尾相接
from lib import *; import pickle
seeds,o=pickle.load(open('../img/streak.pkl','rb')); S=112; CY=1075; H=1500; T=4.0; F=len(o); base=CY+1.6*S
pal=('#17615f','#c5331b'); paper='#f1e6cf'; ink='#17201f'
def pth(seg):
    r='';lx=ly=0
    for i,(u,v) in enumerate(seg):
        X,Y=round((500+v*S)*2),round((CY-u*S)*2)
        if i==0: r+=f'M{X} {Y}'; 
        else:
            a,b=X-lx,Y-ly
            if a==b==0: continue
            r+=('l' if i==1 else (' ' if a>=0 else ''))+f'{a}'+(' ' if b>=0 else '')+f'{b}'
        lx,ly=X,Y
    return r
body=''
for f,fr in enumerate(o):
    g=''
    for c in (0,1):
        for lo,hi,w in ((0,.5,6.4),(.5,1.3,5),(1.3,9,3.6)):
            d=''.join(pth(q) for s,l in zip(seeds,fr) if (s>0)==bool(c) and lo<abs(s)<=hi for q in l); g+=f'<path class="k{c}" stroke-width="{w}" d="{d}"/>'
    body+=f'<g class="f" style="animation-delay:{(f/F-1)*T:.4f}s">{g}</g>'
holes=''.join(f'<circle cx="{n(500+s*S)}" cy="{n(base+4)}" r="{4.5 if abs(s)>.4 else 2.6}" fill="{pal[int(s>0)]}"/>' for s in seeds)
css=f'.f{{visibility:hidden;fill:none;stroke-linejoin:round;stroke-linecap:round;animation:f {T}s step-end infinite}}.k0{{stroke:{pal[0]}}}.k1{{stroke:{pal[1]}}}@keyframes f{{0%{{visibility:visible}}{100/F:.4f}%{{visibility:hidden}}}}@keyframes w{{0%,100%{{transform:rotate(-9deg)}}50%{{transform:rotate(9deg)}}}}.w{{animation:w {T}s ease-in-out infinite}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.f:first-child{{visibility:visible}}}}'
b=f'''<rect width="1000" height="{H}" fill="{paper}"/><g transform="scale(.5)">{body}</g>
<g transform="translate(500 {CY})"><circle r="{S/2+2}" fill="{ink}"/><g class="w"><path d="{star4(S/2-3,.24)}" fill="#ffc53d"/></g></g>
<path d="M0 {n(base+4)}H1000" stroke="{ink}" stroke-width="3"/>{holes}
<g fill="{ink}"><path d="{text('serif','风一直没变，尾巴为什么会摆？',500,1370,66,0,.5)}"/><path d="{text('serifm','圆柱绕流，Re 100。每根墨线都从流场数据里推出来。',500,1440,35,0,.5)}"/></g>'''
svg('03-wake',H,'风一直没变，尾巴为什么会摆？','一颗星停在向上的气流里，身后的青色和朱红色墨线左右交替卷成漩涡。线条由圆柱绕流的数值模拟结果推算，循环播放一个周期。',css,b)
