from props import *

B='#1a73e8'
def pin(c,s=1):
    ball(.27*s,(0,0,.74*s),c,n=20); cyl(.02*s,.52*s,(0,0,.27*s),c,r2=.232*s,n=20); cyl(.125*s,.06*s,(0,-.245*s,.77*s),'#ffffff',(90,0,0),n=22)
def house(x,y,w,d,h,c,roof):
    box((w,d,h),(x,y,h/2+.06),c,bev=.02)
    poly([(-w/2-.05,0),(w/2+.05,0),(0,w*.42)],d+.1,(x,y+d/2+.05,h+.06),roof,(90,0,0))
    for k in(-1,1): box((w*.18,.02,h*.26),(x+k*w*.24,y-d/2-.005,h*.6),'#cfe6ff',bev=0)
    box((w*.2,.02,h*.36),(x,y-d/2-.006,h*.24),'#7a4a34',bev=0)
def block(x,y,w,d,h,c,rows=5):
    box((w,d,h),(x,y,h/2+.06),c,bev=.02); n=max(2,int(w/.22))
    for i in range(n):
        for k in range(rows): box((w/n*.5,.02,h/rows*.45),(x-w/2+w/n*(i+.5),y-d/2-.005,.06+h/rows*(k+.55)),'#e6f2ff',bev=0)
    m=max(2,int(d/.22))
    for i in range(m):
        for k in range(rows): box((.02,d/m*.5,h/rows*.45),(x+w/2+.005,y-d/2+d/m*(i+.5),.06+h/rows*(k+.55)),'#e6f2ff',bev=0)
def leaf(x,y,s): cap((x,y,.05),(x,y,.3*s),.03,'#8a5a3c',n=6); ball(.2*s,(x,y,.45*s),R.choice(['#5fc27a','#4fb06b','#7ad08a']),lump=.1)
def build():
    world('#cfe4ff',.85,'#fff2dc',3.2,az=-30,el=38)
    room('#a9d2ff','#f4efe4',side='#97c6fa',name='AMBLR',sign=B)
    box((8,6,.03),(0,0,.03),'#f4efe4',bev=0)
    for (x,y,w,d,c) in[(-3.1,1.9,1.6,2.0,'#cdeac0'),(-.4,.35,1.2,1.0,'#cdeac0')]: box((w,d,.02),(x,y,.05),c,bev=0)
    poly([(q.x,q.y) for q in curve([(3.99,-1.45,0),(3.3,-1.6,0),(2.75,-1.95,0),(2.6,-2.45,0),(2.2,-2.99,0)])]+[(3.99,-2.99)],.02,(0,0,.046),'#7cbcf5')
    for (x,y,w,d) in[(0,-1.05,8,.42),(0,1.35,8,.36),(-1.75,0,.36,6),(.95,0,.42,6),(2.45,.96,.3,4.05)]: box((w,d,.016+.002*w),(x,y,.062),'#ffffff',bev=0)
    way=[(-3.3,-1.05),(-1.75,-1.05),(-1.75,1.35),(.95,1.35),(.95,-1.05),(2.45,-1.05),(2.45,.55)]
    pts=[]
    for a,b in zip(way[:-1],way[1:]):
        n=max(1,int(math.dist(a,b)/.12)); pts+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,.1) for i in range(n)]
    tube(pts+[(*way[-1],.1)],.06,B,n=8,glow=.9)
    with node('dot',(0,0,0),move=[dict(t='path',pts=[[x,y,.12] for x,y in way],s=1.1,face=0,hold=.6)],poke='boost',travels=True,place=(-.4,1.35,.12)):
        ball(.17,(0,0,.02),'#ffffff',(1,1,.6),n=18,glow=1.4); ball(.12,(0,0,.06),B,(1,1,.75),n=16,glow=2)
    with at((-.4,2.35,.05)):
        for s in(-1,1): 
            for y in(-1,1): tube([(s*.55,y*.42,0),(s*.3,y*.24,.75),(s*.13,y*.12,1.6),(s*.03,y*.03,2.75)],.055,'#c98a5c',n=6,taper=lambda t:1-.55*t)
        for (z,w) in[(.72,.72),(1.5,.36)]: box((w,w*.8,.07),(0,0,z),'#b87848',bev=.01)
        for k in range(5): 
            z=.95+k*.33; q=.25-.045*k; cap((-q,-q*.8,z),(q,-q*.8,z+.22),.018,'#c98a5c',n=5); cap((q,-q*.8,z),(-q,-q*.8,z+.22),.018,'#c98a5c',n=5)
        cap((0,0,2.7),(0,0,3.05),.02,'#c98a5c',n=5)
    with at((-3.1,1.95,.05)):
        for k in range(4): box((1.25-.2*k,.95-.15*k,.2),(0,0,.1+.2*k),'#e8c98a' if k%2 else '#dcb870',bev=.015)
        for x in(-.24,-.08,.08,.24): cyl(.035,.42,(x,-.15,1.0),'#fff6e6',n=8)
        box((.7,.5,.08),(0,0,1.25),'#fff6e6',bev=.01); poly([(-.38,0),(.38,0),(0,.2)],.5,(0,.25,1.29),'#e8745a',(90,0,0))
    block(3.3,1.95,.95,.8,1.5,'#ff9f7a',6); block(1.75,2.25,.75,.7,1.05,'#7ab8ff',4); house(-2.75,-2.35,.8,.7,.55,'#fff6e6','#e8745a'); house(3.2,-.1,.7,.7,.55,'#ffe3a8','#4f8fd8'); house(1.7,-2.2,.7,.65,.5,'#fff6e6','#e8745a')
    for (x,y,s) in[(-3.7,.8,1),(-2.4,2.7,.9),(-.75,.6,1.1),(-.05,.15,.9),(-.5,-.05,.8),(1.75,.35,.9),(1.7,-.2,.75),(-.4,-2.3,.9),(.1,-2.6,1.1),(-.75,-2.65,.8)]: leaf(x,y,s)
    for k,(x,y,c) in enumerate([(-1.75,1.35,'#ea4335'),(.95,1.35,'#fbbc04'),(2.45,.55,'#34a853')]):
        with node(f'pin{k}',(x,y,.12),move=[dict(t='hop',a=.2,s=1.5,ph=k*1.1)],poke='jump'):
            with at((x,y,.12),(0,0,30)): pin(c,1.15)
    with node('phone',(3.15,-.75,.1),move=[dict(t='swing',ax='z',a=.05,s=.8)],poke='jump'):
        with at((-2.75,-.15,.08),(-7,0,24)):
            box((1.3,.16,2.55),(0,0,1.3),'#1c2333',bev=.1,seg=3); box((1.14,.02,2.32),(0,-.085,1.3),'#eaf4ff',bev=0,glow=.8)
            box((1.14,.02,.34),(0,-.1,2.29),B,bev=0,glow=1); text('AMBLR',.33,(0,-.115,2.22),'#ffffff',align='CENTER',ext=.008,glow=2)
            for (a,b,c,d,e) in[(-.3,1.55,.5,.07,'#ffffff'),(.1,1.75,.07,.5,'#ffffff'),(.25,1.3,.5,.07,'#ffffff')]: box((c,.012,d),(a,-.1,b),e,bev=0,glow=1.4)
            tube([(-.42,-.115,1.12),(-.12,-.115,1.55),(.12,-.115,1.55),(.38,-.115,1.95)],.028,B,n=6,glow=2); ball(.075,(.38,-.13,1.97),'#ea4335',(1,.4,1),n=12,glow=2)
            for k in range(11): box((.045,.015,.08+.26*abs(math.sin(k*1.1+.4))),(-.4+k*.08,-.11,.72),B if k%2 else '#8cc4f7',bev=0,glow=1.8)
            for k in range(3): box((.75-.15*k,.012,.045),(-.08-.07*k,-.1,.42-k*.1),'#9fb4cc',bev=0,glow=.9)
    def buds():
        head('#c98d64'); face('#c98d64',brow='#3a241a'); shorthair('#3a241a',0)
        for k in(-1,1): soft((.1,.2,.24),(k*.32,.02,.0),'#ffffff',p=2.6,n=16)
        tube([(.33*math.cos(a),.02,.05+.36*math.sin(a)) for a in [math.pi*i/14 for i in range(15)]],.035,'#ffffff',n=7)
    def cell(): box((.16,.035,.28),(0,-.07,.09),'#1c2333',(-18,0,0),bev=.02); box((.135,.01,.24),(0,-.05,.094),'#8cc4f7',(-18,0,0),bev=0,glow=1.5)
    person((-.35,-1.1,.08),48,1.3,skin='#c98d64',shirt='#ff8a5a',pants='#2f5fae',legs=STRIDE,arms=[SWINGARMS[0],((.25,0,.4),(.37,-.12,.2),(.22,-.36,.34))],lean=4,head_=buds,extra=dict(r=cell),back=lambda:soft((.4,.22,.48),(0,.27,.24),B,p=3.4),name='walker',look=-14)
    with node('bubble',(.55,-1.35,2.45),move=[dict(t='bob',a=.06,s=1.3)],poke='jump'):
        with at((.75,-1.2,2.85),(0,0,18)):
            box((1.5,.14,.62),(0,0,0),'#ffffff',bev=.07,seg=2); poly([(-.5,0),(-.2,0),(-.6,-.32)],.1,(.0,.05,-.28),'#ffffff',(90,0,0))
            for k in range(9): cap((-.54+k*.135,-.09,-.05-.14*abs(math.sin(k*.9+.5))),(-.54+k*.135,-.09,.05+.14*abs(math.sin(k*.9+.5))),.027,B,n=6,glow=1.6)
    lamp('AREA',(0,-1,3.55),130,'#fffaf0',5)
