# 布艺小村：星星掉进灯笼，灯亮，整座村子跟着亮。两张同机位的渲染叠在一起，中间用一圈软边的光推开
from lib import *
from PIL import Image
import random,sys
def make(name,on,off,W,IH,crop,LX,LY,band,text_,T=12.):
    random.seed(4); H=IH+band
    im=lambda f:Image.open('../img/'+f).convert('RGB').crop(crop)
    A,B=b64(im(on),80),b64(im(off),74)
    ys=-90; sx=LX-190; t0,t1=.5,1.75
    css=''; k=[(0,tr(sx,ys,0,1)+';opacity:1','linear')]
    N=26
    for i in range(N+1):
        u=i/N; k.append((t0+(t1-t0)*u,tr(sx+(LX-sx)*(1-(1-u)**1.5),ys+(LY-ys)*u*u,u*420,round(1-.72*max(0,(u-.7)/.3)**1.5,3))+';opacity:1','linear'))
    k+=[(t1+.25,tr(LX,LY,450,.5)+';opacity:1','ease-out'),(t1+.6,tr(LX,LY,450,.26)+';opacity:1'),(T-1.4,tr(LX,LY,450,.26)+';opacity:1'),(T-.9,tr(LX,LY,450,.0)+';opacity:0'),(T-.89,tr(sx,ys,0,1)+';opacity:0'),(T-.01,tr(sx,ys,0,1)+';opacity:0')]
    css+=kf('s',T,k)
    R=1.35*max(((LX-x)**2+(LY-y)**2)**.5 for x in(0,W) for y in(0,IH))
    css+=kf('m',T,[(0,tr(LX,LY,s=0)),(t1-.05,tr(LX,LY,s=0),'cubic-bezier(.2,.7,.3,1)'),(t1+.35,tr(LX,LY,s=.16),'cubic-bezier(.5,0,.3,1)'),(t1+2.3,tr(LX,LY,s=1)),(T,tr(LX,LY,s=1))])
    css+=kf('on',T,[(0,'opacity:0'),(t1-.06,'opacity:0','step-end'),(t1-.05,'opacity:1'),(T-1.5,'opacity:1','ease-in-out'),(T-.15,'opacity:0')])
    css+=kf('fl',T,[(0,'opacity:0'),(t1-.02,'opacity:0','ease-out'),(t1+.1,'opacity:.95','ease-out'),(t1+1.1,'opacity:.3'),(T-1.5,'opacity:.3'),(T-.6,'opacity:0')])
    css+='@keyframes fk{0%,100%{opacity:1}23%{opacity:.8}41%{opacity:1}58%{opacity:.86}77%{opacity:.97}}@keyframes f1{0%,100%{transform:translate(0,0)}33%{transform:translate(26px,-22px)}66%{transform:translate(-14px,-38px)}}@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}'
    css+=f'.a{{animation-duration:{T}s;animation-iteration-count:infinite;animation-fill-mode:both}}.k{{animation:fk 2.7s infinite}}.f{{animation:f1 9s infinite ease-in-out}}.f circle{{animation:tw 3.4s infinite ease-in-out}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.mc{{transform:translate({LX}px,{LY}px)}}.st{{transform:translate({LX}px,{LY}px) scale(.26)}}}}'
    ff=''
    for i in range(20):
        x,y=random.uniform(.05,.95)*W,random.uniform(.42,.95)*IH
        if abs(x-LX+130)<170 and abs(y-LY)<130: continue
        ff+=f'<g transform="translate({x:.0f} {y:.0f})"><g class="f" style="animation-delay:-{random.uniform(0,9):.1f}s"><circle r="13" fill="url(#g)" style="animation-delay:-{random.uniform(0,3.4):.1f}s"/></g></g>'
    defs=f'<radialGradient id="r"><stop offset="0" stop-color="#fff"/><stop offset=".62" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient><radialGradient id="g"><stop offset="0" stop-color="#fffbe0"/><stop offset=".28" stop-color="#ffe48a" stop-opacity=".85"/><stop offset="1" stop-color="#ffc24a" stop-opacity="0"/></radialGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{IH}"><g class="a mc" style="animation-name:m"><circle r="{R:.0f}" fill="url(#r)"/></g></mask><clipPath id="c"><path d="M0 0H{W}V{IH}H0Z"/></clipPath>'
    st='<path d="M-6 -80L-30 -330M8 -84L-4 -300" stroke="#ffe7a6" stroke-width="5" stroke-linecap="round" opacity=".5" transform="rotate(-12)"/>' if 0 else ''
    star=f'<path d="{star4(64,.27)}" fill="#ffc53d" stroke="#7a4a12" stroke-width="5" stroke-linejoin="round"/><path d="{star4(47,.27)}" fill="none" stroke="#fff3cf" stroke-width="4" stroke-dasharray="9 7" stroke-linecap="round"/>'
    body=f'''<rect width="{W}" height="{H}" fill="#0d1230"/><g clip-path="url(#c)"><image width="{W}" height="{IH}" preserveAspectRatio="none" href="{B}"/>
<g class="a" style="animation-name:on"><g mask="url(#m)"><image width="{W}" height="{IH}" preserveAspectRatio="none" href="{A}"/>{ff}</g></g>
<g class="a" style="animation-name:fl"><circle class="k" cx="{LX}" cy="{LY}" r="190" fill="url(#g)"/></g>
<g class="a st" style="animation-name:s">{star}</g></g>
<path d="M0 {IH+16}H{W}" stroke="#e9d9a8" stroke-width="4" stroke-dasharray="22 14" stroke-linecap="round" opacity=".85"/>{text_(IH)}'''
    svg(name,H,'两个人，提着一颗星回家。','夜里的布艺小村没有灯。一颗星掉进女孩手里的灯笼，灯亮了，光一圈圈推开，窗户、路灯和草地都亮起来。两个布偶牵着手往家走，小狗跟在旁边。',css,body,defs,W=W)
make('04-village','ona.png','offga.png',1000,1300,(0,0,1000,1300),705,858,180,lambda y:f'<path fill="#f8ecc9" d="{text("kai","两个人，提着一颗星回家。",500,y+118,76,0,.5)}"/>')
make('04-village-w','onb.png','offgb.png',1600,810,(0,45,1600,855),889,623,130,lambda y:f'<path fill="#f8ecc9" d="{text("kai","两个人，提着一颗星回家。",48,y+96,72,0)}"/><path fill="#b9bfdc" d="{text("kai","点进去，可以拖着转",1552,y+92,38,0,1)}"/>')
