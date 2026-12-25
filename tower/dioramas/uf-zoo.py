from props import *

T=.52
def island(cx,cy,z,cells,top,side='#8a5a4a',deep=('#7a4c44','#64403f','#4f3339','#3d2832'),sz=T):
    C={(i,j) for i,j in cells}
    def inner(k):
        S=set(C)
        for _ in range(k): S={(i,j) for i,j in S if all((i+a,j+b) in S for a,b in((1,0),(-1,0),(0,1),(0,-1)))}
        return S
    for i,j in C:
        c=top(i,j); box((sz,sz,.09),(cx+i*sz,cy+j*sz,z-.045),c,bev=.012); box((sz*.985,sz*.985,.13),(cx+i*sz,cy+j*sz,z-.15),side,bev=.01)
    for k in range(4):
        S=inner(k) if k<3 else {c for c in inner(2) if R.random()<.7}
        for i,j in S: h=.2+R.uniform(0,.12); q=sz*(1.0-.06*k); box((q,q,h+.1),(cx+i*sz+R.uniform(-.03,.03),cy+j*sz+R.uniform(-.03,.03),z-.2-.21*k-h/2),deep[k],(R.uniform(-4,4),R.uniform(-4,4),R.uniform(-6,6)),bev=.03)
def fence(P,h=.17,c='#fff3dc'):
    for a,b in zip(P[:-1],P[1:]):
        n=max(1,round(math.dist(a,b)/.2))
        for i in range(n+1): x,y=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n; box((.045,.045,h),(x,y,a[2]+h/2),c,bev=.008)
        for q in(.45,.85): cap((*a[:2],a[2]+h*q),(*b[:2],b[2]+h*q),.014,c,n=5)
def bush(x,y,z,s,c):
    for q in range(4): ball(.17*s,(x+R.uniform(-.14,.14)*s,y+R.uniform(-.12,.12)*s,z+(.1+R.uniform(0,.12))*s),c,lump=.08)
def build():
    world('#7f8cf0',.85,'#e8e4ff',2.6,az=-30,el=38)
    room('#3a3aa0','#2a2a7c',side='#333290',name='U.F. ZOO',sign='#1b8fc4',slab='#c9cdf4')
    for k in range(130):
        r=R.uniform(.012,.03); c=R.choice(['#ffffff','#bff4ff','#fff0c0']); x=R.uniform(-3.9,3.9); z=R.uniform(.3,3.6)
        if k%3 and 1.1<x<3.5 and 2.55<z<3.2: continue
        if k%3: ball(r,(x,2.95,z),c,(1,.4,1),n=6,glow=3)
        else: ball(r,(-3.95,R.uniform(-1.6,2.9),R.uniform(.3,3.6)),c,(.4,1,1),n=6,glow=3)
    with node('planet',(-2.75,1.95,2.8),move=[dict(t='bob',a=.05,s=.6)],poke='spin'):
        with at((-2.75,1.95,2.8),(14,18,0)):
            bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=30,v_segments=20,radius=.56); M=GM[-1].inverted(); add(bm,lambda co,p:['#ff8fc4','#ffb0d4','#e86fb0','#ffc6de'][int(((M@p.center).z+.6)*8)%4],0,True,GM[-1])
            for r,c in((.78,'#ffe08a'),(.92,'#ffc53a')): tube([(r*math.cos(a),r*math.sin(a),0) for a in [2*math.pi*i/40 for i in range(40)]],.035,c,n=6,closed=True)
    ball(.2,(3.35,2.7,1.5),'#9adcf4',n=16)
    for t,x,sz in(('U.F. ZOO',2.3,1.0),):
        text(t,sz,(x,2.93,2.72),'#1c6fa8',ext=.05,align='CENTER',space=1.02)
        with node('neon',move=[dict(t='glow',a=.14,s=2.4)],poke='flash'): text(t,sz,(x,2.86,2.72),'#8ff0ff',ext=.012,glow=4,align='CENTER',space=1.02)
    for (x,y,s) in[(-2.75,-2.45,1.05),(-1.7,-2.65,.8),(-.6,-2.65,1.0),(.75,-2.6,.85),(3.45,-2.6,.8),(3.3,.4,1.0),(-3.4,.1,.9),(1.75,2.0,1.0),(3.2,2.3,1.1),(-.4,2.3,1.0),(-3.2,2.1,1.1)]: cloud(x,y,.16,s,R.choice(['#4a86e0','#5f9cf0','#3f74d0']))
    A=[(i,j) for i in range(-3,4) for j in range(-2,4) if (i,j) not in((-3,-2),(3,-2),(3,3),(-3,3),(2,3))]; ax,ay,az=-1.45,-.35,1.12
    path={(-1,-2),(-1,-1),(0,-1),(1,-1),(2,-1),(-1,0),(-1,1),(-1,2)}
    ice={(0,1),(1,1),(0,2),(1,2),(2,1),(2,2),(0,3),(1,3),(2,0),(1,0),(0,0),(3,0),(3,1),(3,2)}
    def top(i,j):
        if (i,j) in path: return '#a8a6b8' if (i+j)%2 else '#9b99ad'
        if (i,j) in ice: return '#7fd6f2' if (i+j)%2 else '#94e0f6'
        return '#7ccf4e' if (i+j)%2 else '#6cc043'
    island(ax,ay,az,A,top)
    def P(i,j,z=0): return (ax+i*T,ay+j*T,az+z)
    with at(P(-2.1,1.6)):
        tube([(0,0,0),(.03,.0,.35),(-.03,.03,.7),(.02,.0,.95)],.13,'#8a5230',n=9,taper=lambda t:1.15-.6*t); cap((0,0,.55),(.3,-.1,.82),.045,'#8a5230',.03)
        for (x,y,z,r) in[(0,0,1.15,.36),(-.28,.05,.98,.27),(.3,-.05,1.0,.28),(.06,.22,1.0,.27),(.05,-.2,.95,.24)]: ball(r,(x,y,z),R.choice(['#3fae5a','#52c26a','#359a50']),lump=.09)
        tube([(.34,-.2,.98),(.36,-.24,.6),(.34,-.25,.36)],.014,'#359a50',n=5)
    monkey(P(-2.2,.35),25,.62,'monkey',[dict(t='hop',a=.12,s=3.1)]); fence([P(-2.45,-.45),P(-1.55,-.45),P(-1.55,2.4)])
    for q,(x,y) in enumerate([(-2.7,-.9),(-1.7,-1.45),(-2.2,-1.3)]): bush(*P(x,y),.8,['#3fae5a','#ff8fc4','#52c26a'][q])
    soft((1.05,.86,.16),P(1.0,2.0,.03),'#f4fcff',p=2.8); soft((.5,.42,.3),P(1.9,2.6,.1),'#e2f6ff',p=3.4,rot=(0,0,25)); soft((.34,.3,.46),P(2.3,2.2,.16),'#f4fcff',p=3.4,rot=(0,0,-15))
    beast(P(.95,1.95,.1),28,.62,'#ffffff',name='polarbear',ear='#dfeaf0'); fence([P(-.45,.45),P(-.45,3.3)],c='#dff6ff'); fence([P(-.45,.45),P(.6,.45)],c='#dff6ff')
    for (i,j) in[(2.4,.4),(2.0,-.05),(2.75,1.1)]: tube([(P(i,j)[0]+.13*math.cos(a),P(i,j)[1]+.07*math.sin(a),az+.006) for a in [2*math.pi*k/14 for k in range(14)]],.009,'#d9f8ff',n=4,closed=True)
    V=[(-1,-1.6,'#ff8fc4',1),(-1,.7,'#ffd23f',0),(.2,-1,'#b88cff',2),(1.05,-1.1,'#ff9a4a',0),(1.8,-.9,'#5fe0c0',1),(-.95,1.9,'#8fd8ff',2)]
    for k,(i,j,c,kd) in enumerate(V): visitor(P(i,j),c,kd,.86,f'v{k}',k*.9)
    B=[(i,j) for i in range(-1,2) for j in range(-1,2)]; bx,by,bz=2.75,1.35,1.5
    island(bx,by,bz,B,lambda i,j:'#a8a6b8' if (i,j)==(-1,0) else '#f0cf74' if (i+j)%2 else '#e8c25e')
    with at((bx,by,bz)):
        beast((.22,.05,0),-20,.62,'#ffffff',name='zebra',long=True,stripes='#241f2c',mane='#241f2c'); fence([(-.4,-.72,0),(.72,-.72,0),(.72,.72,0),(-.4,.72,0)]); pal=.5
        tube([(-.45,.5,0),(-.4,.5,.4),(-.3,.48,.74)],.05,'#a8683e',n=7); [lock([(-.3,.48,.74),(-.3+.22*math.cos(a),.48+.22*math.sin(a),.82),(-.3+.42*math.cos(a),.48+.42*math.sin(a),.66)],.06,'#52c26a') for a in [2*math.pi*i/6 for i in range(6)]]
    a=Vector(P(3.5,1)); b=Vector((bx-1.5*T,by,bz)); n=6
    for i in range(n+1): q=a.lerp(b,i/n); box((.11,.42,.04),(q.x,q.y,q.z-.07*math.sin(math.pi*i/n)),'#c98a5c',(0,-25,8),bev=.008)
    with at(P(-1,-2.0)):
        for x in(-.3,.3): 
            for y in(-.12,.12): box((.06,.06,.66),(x,y,.33),'#8a5230',bev=.01)
        poly([(-.46,0),(.46,0),(0,.3)],.5,(0,.25,.62),'#3fae5a',(90,0,0),bev=.015); box((.5,.04,.17),(0,-.27,.72),'#fff6e6',bev=.02); text('ZOO',.2,(0,-.295,.665),'#1b8fc4',align='CENTER',ext=.004)
    ux,uy=.75,1.75
    with node('ufo',(ux,uy,2.75),move=[dict(t='bob',a=.07,s=1.5),dict(t='swing',ax='y',a=.05,s=1.1),dict(t='swing',ax='x',a=.04,s=.8)],poke='shake'):
        with at((ux,uy,2.75)):
            lathe([(0,-.19),(.34,-.17),(.7,-.05),(.86,.03),(.82,.09),(.5,.17),(.4,.19)],(0,0,0),'#c9d2ea',n=32); lathe([(.866,.0),(.885,.035),(.86,.06)],(0,0,0),'#7a86b8',n=32); cyl(.33,.05,(0,0,-.19),'#8ff7ff',n=26,glow=4)
            with joint('ufo.lights',(0,0,0),[dict(t='spin',ax='z',s=1.4)]):
                for k in range(10): q=2*math.pi*k/10; ball(.05,(.66*math.cos(q),.66*math.sin(q),-.085),['#c8f000','#22c3ee'][k%2],n=8,glow=5)
            with at((0,0,.2),(0,0,20),.36):
                soft((1.0,.8,.8),(0,0,.42),'#c8f000',p=2.3); [soft((.1,.06,.14),(k*.22,-.38,.46),INK,p=2,n=10) for k in(-1,1)]; [cap((k*.25,0,.75),(k*.3,0,1.0),.04,'#c8f000') for k in(-1,1)]; [ball(.07,(k*.3,0,1.02),'#c8f000',n=10) for k in(-1,1)]; tube([(-.1+.2*i/6,-.4,.28-.05*math.sin(math.pi*i/6)) for i in range(7)],.02,INK,n=5)
            with joint('ufo.dome',(0,0,0),see=.28): lathe([(.44,0),(.43,.16),(.36,.34),(.22,.47),(0,.52)],(0,0,.18),'#bff4ff',n=26,glow=1.2)
    with node('beam',(ux,uy,2.5),move=[dict(t='glow',a=.3,s=3)],poke='flash',see=.34):
        lathe([(.55,-2.4),(.28,0)],(ux,uy,2.54),'#a8fbff',n=28,glow=3)
    tube([(ux+.64*math.cos(a),uy+.64*math.sin(a),.05) for a in [2*math.pi*i/30 for i in range(30)]],.03,'#8ff7ff',n=6,closed=True,glow=4)
    with node('lifted',(ux,uy,1.05),move=[dict(t='bob',a=.16,s=1.1),dict(t='spin',ax='z',s=.7)],poke='spin'): beast((ux,uy,.78),0,.6,'#ffffff',belly='#ffb8c8',snout='#e88aa0',stripes=None,name=None); ball(.1,(ux+.13,uy+.08,1.27),'#2a2630',(1,1.3,.6),n=10); ball(.08,(ux-.12,uy-.1,1.2),'#2a2630',(.8,1.2,.8),n=10)
    soft((1.75,1.5,.42),(2.55,-1.7,.22),'#7ccf4e',p=2.7); soft((1.6,1.35,.5),(2.55,-1.7,.12),'#8a5a4a',p=2.7)
    alien((2.6,-1.72,.42),6,.98)
    lamp('AREA',(0,-1.5,3.55),190,'#e4e8ff',5); lamp('POINT',(ux,uy-.7,1.7),22,'#8ff7ff',.4); lamp('POINT',(1.5,2.2,3.0),14,'#8ff0ff',.6)
