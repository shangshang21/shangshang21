# 第一格：掉进九个宇宙。每条是一部短片里的一帧，星星掉进哪条，哪条就张开，星星也换成那条的画法
from lib import *
from PIL import Image
import math,random; random.seed(3)
HD,C,O=262,140,470; N=9; H=HD+C*(N-1)+O; LX=850
K={ # 眼镜中心、宽（1080x1920 坐标）
'ink':(400,1040,260,'0417','剑客'),'hose':(566,1213,240,'1930','夜班员'),'pixel':(678,1182,190,'0008','小兵'),'paper':(419,1290,220,'7702','守塔人'),'neon':(321,926,195,'2099','骑手'),
'red':(527,1085,165,'1922','工人'),'bau':(558,1018,300,'1919','圆'),'wave':(319,843,290,'1831','钓鱼的人'),'cub':(356,856,240,'1907','七张脸')}
order='ink hose pixel paper neon red bau wave cub'.split()
def band(k):
    cx,cy,w=K[k][:3]; im=Image.open(f'../img/raw_{k}.png'); f=im.width/1080; S=max(300/w,400/cx,600/(1080-cx)); x0=cx-400/S; y0=cy-86/S
    return im.resize((1300,611),Image.NEAREST if k=='pixel' else Image.LANCZOS,box=(x0*f,y0*f,(x0+1000/S)*f,(y0+470/S)*f))
rnd=lambda a:random.uniform(-a,a)
def rough(r,k,j,m=7):  # 毛边星
    pts=[]; 
    for i in range(8):
        a0,a1=i*math.pi/4,(i+1)*math.pi/4; r0,r1=(r,r*k)if i%2==0 else(r*k,r)
        for q in range(m): u=q/m; x=(1-u)*r0*math.sin(a0)+u*r1*math.sin(a1); y=-((1-u)*r0*math.cos(a0)+u*r1*math.cos(a1)); pts.append((x+rnd(j),y+rnd(j)))
    return 'M'+'L'.join(f'{n(a)} {n(b)}' for a,b in pts)+'Z'
def star(k):
    s=star4(66,.24)
    if k=='ink': return ''.join(f'<path d="M{n(x)} {-60-rnd(14):.0f}q{n(rnd(5))} -60 {n(rnd(6))} {-90-rnd(50):.0f}" stroke="#15130f" stroke-width="{w}" stroke-linecap="round" fill="none" opacity="{o}"/>' for x,w,o in((-16,5,.5),(0,13,.85),(15,4,.6),(26,2.5,.5)))+f'<path d="{rough(70,.3,3.2)}" fill="#15130f"/><circle cx="52" cy="44" r="6" fill="#15130f"/><circle cx="-47" cy="54" r="4"/><circle cx="66" cy="22" r="3"/>'
    if k=='hose': return ''.join(f'<path d="M{x} {-72 if x else -84}v{-l}" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for x,l in((-26,60),(0,100),(26,60)))+f'<g stroke="#111" stroke-width="7" stroke-linecap="round" fill="none"><path d="M-12 40q-10 26 -22 40M12 40q10 26 22 40"/><path d="M-46 84q0 -14 16 -8zM46 84q0 -14 -16 -8z" fill="#fff"/></g><path d="{star4(70,.36)}" fill="#fff" stroke="#111" stroke-width="6" stroke-linejoin="round"/><g fill="#111"><path d="M-10 -12a7 12 0 1 0 .1 0zM10 -12a7 12 0 1 0 .1 0z"/><path d="M-12 18q12 12 24 0" stroke="#111" stroke-width="4" fill="none"/></g>'
    if k=='pixel':
        g=['....a....','....a....','...aba...','..aabaa..','aabbbbbaa','..aabaa..','...aba...','....a....','....a....'];u=15
        r=''.join(f'<rect x="{(x-4.5)*u}" y="{(y-4.5)*u}" width="{u+.4}" height="{u+.4}" fill="{ {"a":"#ffcc4d","b":"#fff6c9"}[c]}"/>' for y,l in enumerate(g) for x,c in enumerate(l) if c!='.')
        return r+''.join(f'<rect x="-7.5" y="{-100-i*32}" width="15" height="15" fill="#ffcc4d" opacity="{.9-i*.2}"/>' for i in range(4))
    if k=='paper': return ''.join(f'<path d="{star4(r,.26)}" transform="translate({o} {o*1.6})" fill="{c}"/>' for r,o,c in((78,7,'rgba(10,30,70,.35)'),(78,0,'#ffb84a'),(60,4,'rgba(120,70,0,.3)'),(60,0,'#ffd97a'),(38,3,'rgba(120,70,0,.25)'),(38,0,'#fff5d2')))
    if k=='neon': return f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="M0 -84V-230" stroke="#19e3ff" stroke-width="16" opacity=".22"/><path d="M0 -84V-230" stroke="#c9fbff" stroke-width="4"/><path d="{s}" stroke="#ff2fd0" stroke-width="30" opacity=".16"/><path d="{s}" stroke="#ff2fd0" stroke-width="16" opacity=".35"/><path d="{s}" stroke="#ffe3fa" stroke-width="5" fill="#2a0b4a"/></g>'
    if k=='red': return '<path d="M0 -210L16 -60H-16Z" fill="#17130f"/><path d="M0 -80L20 -20L80 0L0 0Z" fill="#c8231b"/><path d="M80 0L20 20L0 80L0 0Z" fill="#17130f"/><path d="M0 80L-20 20L-80 0L0 0Z" fill="#c8231b"/><path d="M-80 0L-20 -20L0 -80L0 0Z" fill="#17130f"/><circle r="11" fill="#efe2c0"/>'
    if k=='bau': return '<g stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M0 -80L24 -24L80 0L0 0Z" fill="#d8261c"/><path d="M80 0L24 24L0 80L0 0Z" fill="#f2c60f"/><path d="M0 80L-24 24L-80 0L0 0Z" fill="#1d4aa0"/><path d="M-80 0L-24 -24L0 -80L0 0Z" fill="#f6f1e2"/></g>'
    if k=='wave': return f'<path d="{s}" fill="#f4e8cd" stroke="#1d3557" stroke-width="7" stroke-linejoin="round" transform="scale(1.12)"/><g stroke="#1d3557" stroke-width="3" stroke-linecap="round" fill="none">'+''.join(f'<path d="M0 {y}H{n(max(6,(34-abs(y))*.6+8))}"/>' for y in range(-36,40,9))+'<path d="M-14 -92V-150M0 -100V-196M14 -92V-160" stroke-width="5"/></g>'
    if k=='cub':
        P=[(0,-84),(19,-19),(84,0),(19,19),(0,84),(-19,19),(-84,0),(-19,-19)]; c=['#e9dcbc','#8a6a45','#4d6272','#c9a46a','#31404b','#e9dcbc','#a07f52','#6f8794']; z=(5,-4)
        return ''.join(f'<path d="M{z[0]} {z[1]}L{P[i][0]} {P[i][1]}L{P[(i+1)%8][0]} {P[(i+1)%8][1]}Z" fill="{c[i]}" stroke="#1f1a14" stroke-width="3.5" stroke-linejoin="round"/>' for i in range(8))+'<path d="M-40 -6h26M-34 -1h20M30 4h26M26 9h20" stroke="#1f1a14" stroke-width="2"/>'
# —— 时间
t0,per,tr_=.5,1.22,.42
T=t0+per*N+1.35
ease=lambda u:u*u*(3-2*u) if 0<u<1 else (0 if u<=0 else 1)
def op(t): # 哪一条张开：-1.. 连续值，0=第0条。8=最后一条
    v=0.
    if t<t0+tr_: return ('first',ease((t-t0+.12)/tr_))
    for i in range(1,N): v+=ease((t-(t0+per*i))/tr_)
    return ('run',v)
def ytop(i,t):
    m,v=op(t); base=HD+C*i
    if m=='first': return base+(O-C)*v if i>0 else base   # 从"全收着、末条张开"变成"第0条张开"
    return base+(O-C)*(1-min(1,max(0,v-(i-1)))) if i>0 else base
def s(t):
    if t<t0+.35: u=t/(t0+.35); return -90+(HD+190+90)*(u*.55+u*u*.45)
    a=t-(t0+.35); e=T-1.35
    if t<e: return HD+190+a*C/per*1.0+16*math.sin(a*2*math.pi/per)
    y=s(e-1e-6); b=t-e; return y+90*b+520*b*b
def sx(t): return 905-55*ease(t/2.2)+0
ts=set([0,T])
for i in range(N):
    a=t0-.12 if i==0 else t0+per*i
    for q in range(11): ts.add(round(a+tr_*q/10,3))
q=0
while q<T: ts.add(round(q,2)); q+=.12
ts=sorted(x for x in ts if x<=T)
css='';body='';defs=''
for i,k in enumerate(order):
    ys=[ytop(i,t) for t in ts]
    # 只留变化点
    ks=[(t,tr(0,y),'linear') for j,(t,y) in enumerate(zip(ts,ys)) if j in(0,len(ts)-1) or abs(ys[j-1]-y)>.05 or abs(ys[j+1]-y)>.05]
    if i: css+=kf(f'b{i}',T,ks)
    vis=[(t,y) for t,y in zip(ts,ys) if -260<s(t)-y<O+330 and (i==0 or s(t)>y-260)]
    ks=[(t,tr(sx(t),s(t)-y,14*math.sin(t*3)),'linear') for t,y in vis]
    css+=kf(f's{i}',T,ks)
    defs+=f'<clipPath id="c{i}"><path d="M0 {14 if i%2 else 0}L1000 {0 if i%2 else 14}V{O+(0 if i==N-1 else 40)}H0Z"/></clipPath>'
    num,role=K[k][3:5]; tw=sum(glyph('heim',c,0,0,38)[1] for c in num+' '+role)
    fg,bgc=('#fff7e4','#14110d')
    body+=f'<g'+(f' class="a" style="animation-name:b{i}"' if i else f' transform="translate(0 {HD})"')+f'><g clip-path="url(#c{i})"><image width="1000" height="{O}" preserveAspectRatio="none" href="{b64(band(k),78)}"'+(' style="image-rendering:pixelated"' if k=='pixel' else '')+f'/><g class="a x" style="animation-name:s{i}">{star(k)}</g></g><path d="M0 {14 if i%2 else 0}L1000 {0 if i%2 else 14}" stroke="#f3e9d2" stroke-width="9"/><g transform="translate(0 {30 if i%2 else 26})"><path d="M0 0H{n(tw+44)}L{n(tw+34)} 56H0Z" fill="{bgc}"/><path fill="{fg}" d="{text("heim",num+" "+role,22,41,38)}"/></g></g>'
# —— 题目：每个字来自一部片子的字体
q1=[('ma','掉',118),('hei','进',100),('pixel','别',108),('kai','的',100),('neon','宇',112),('smiley','宙',108),('serif','，',100)]
q2=[('le','我',108),('neon','会',112),('serif','是',104),('wd','谁',112),('ma','？',120)]
def line(q,x,y):
    r=''
    for f,c,z in q: d,w=glyph(f,c,x,y,z); r+=f'<path d="{d}"/>'; x+=w+(-30 if c=='，' else 6)
    return r
head=f'<g fill="#14110d">{line(q1,34,122)}{line(q2,34,232)}</g>'
css+=kf('h',T,[(t,tr(sx(t),s(t),t*120),'linear') for t in ts if s(t)<HD+160])
DL=float(open('tout_p.txt').read())+.15   # 和第零格同一个节拍：星星从名字里掉出去，这一格才开始
css+=f'.a{{animation-duration:{T:.2f}s;animation-delay:{DL:.2f}s;animation-iteration-count:infinite;animation-fill-mode:both}}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.x{{opacity:0}}'+''.join(f'g[style*="name:b{i}"]{{transform:translateY({HD+C*i}px)}}' for i in range(1,N))+'}'
body=f'<rect width="1000" height="{H}" fill="#f3e9d2"/>{head}<g class="a x" style="animation-name:h"><path d="{star4(62,.2)}" fill="#ffc53d" stroke="#14110d" stroke-width="7" stroke-linejoin="round"/></g>'+body
svg('01-films',H,'掉进别的宇宙，我会是谁？','九条横幅叠在一起，是九部短片里同一个戴眼镜的人：水墨、橡皮管动画、像素、剪纸、霓虹、构成主义、包豪斯、浮世绘、立体主义。星星掉进哪一条，那一条就张开，星星也换成那一条的画法。',css,body,defs)
print('T',T,'H',H)
