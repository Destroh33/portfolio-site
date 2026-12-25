from props import *

G='#00ff3c'
def crt(loc,yaw,c,kind,s=1):
    with at(loc,(0,0,yaw),s):
        box((.98,.7,.82),(0,.1,0),'#2b332f',bev=.06); box((.8,.03,.64),(0,-.255,0),'#07120b',bev=.02); box((.72,.02,.56),(0,-.268,0),'#0d3a1c',bev=0,glow=.7)
        if kind=='eye':
            tube([(.27*math.cos(a),-.285,.15*math.sin(a)) for a in [2*math.pi*i/18 for i in range(18)]],.022,c,n=5,closed=True,glow=4); ball(.085,(0,-.28,0),c,(1,.3,1),n=12,glow=5)
        elif kind=='wave': tube([(-.32+.64*i/20,-.285,.17*math.sin(i*.9)*math.cos(i*.33)) for i in range(21)],.018,c,n=5,glow=4)
        elif kind=='bars':
            for q in range(7): box((.1,.015,.54),(-.309+q*.103,-.283,0),['#ffffff','#ffe14a','#3fd0ff',G,'#ff4fd0','#ff3d3d','#3f5bff'][q],bev=0,glow=1.6)
        else:
            for q in range(4): box((.5-.09*q,.015,.05),(-.05,-.285,.18-q*.11),c,bev=0,glow=3)
def build():
    world('#a8d8b8',.75,'#e8ffe8',2.4,az=-30,el=32)
    room('#3d6a52','#53645a',side='#335a46',name='MKULTRA',sign='#1f7a3c')
    for i in range(8):
        for j in range(6): box((.96,.96,.02),(-3.5+i,-2.5+j,.03),'#6b7d71' if (i+j)%2 else '#5b6d62',bev=.012)
    box((7.99,.03,.16),(0,2.96,1.35),'#0f3d22',bev=0); box((7.98,.02,.05),(0,2.94,1.35),G,bev=0,glow=2.2); box((.02,4.6,.05),(-3.955,.66,1.35),G,bev=0,glow=2.2)
    with at((-2.55,1.55,0)):
        cyl(1.22,.34,(0,0,.17),'#28332d',n=26,bev=.04); cyl(1.22,.3,(0,0,3.4),'#28332d',n=26,bev=.04)
        bm=bmesh.new(); R0=1.08; n=22; V=[]
        for i in range(n+1):
            a=math.radians(-32+(244)*i/n); V.append((bm.verts.new((R0*math.cos(a),R0*math.sin(a),.34)),bm.verts.new((R0*math.cos(a),R0*math.sin(a),3.26))))
        for i in range(n): bm.faces.new((V[i][0],V[i+1][0],V[i+1][1],V[i][1])); 
        add(bm,'#0c8f35',.9,True,GM[-1]); 
        for a in (-32,212,90,28,152): cyl(.06,2.95,(1.1*math.cos(math.radians(a)),1.1*math.sin(math.radians(a)),1.8),'#28332d',n=8)
        ball(.62,(0,.15,1.55),'#4c6b52',(1,.9,1.25),n=20); ball(.2,(.05,-.4,1.75),'#eaffd8',(1,.6,1),n=14,glow=1.6); ball(.09,(.06,-.52,1.75),'#0a140c',(1,.6,1.4),n=10)
        for k in range(8):
            a=math.radians(-150+k*17+8); L=1.1+.35*(k%3)
            tube([(.3*math.cos(a),.1+.3*math.sin(a),1.2),(.75*math.cos(a),.75*math.sin(a),.85+.3*(k%2)),(1.15*math.cos(a),1.15*math.sin(a),.62),(1.5*L*math.cos(a)*.85,1.5*L*math.sin(a)*.85,.2),(1.75*L*math.cos(a+.18)*.9,1.75*L*math.sin(a+.18)*.9,.14),(1.9*L*math.cos(a+.34)*.88,1.9*L*math.sin(a+.34)*.88,.3)],.17,'#5d8061',n=9,taper=lambda t:1-.8*t)
    for k in range(3):
        with node(f'tentacle{k}',(-2.0+.45*k,.62,1.0),move=[dict(t='swing',ax='y',a=.13,s=1.1+.25*k),dict(t='swing',ax='x',a=.08,s=.9+.2*k)]):
            x=-2.0+.45*k; tube([(x,.75,1.0),(x+.15,.3,1.35),(x+.3+.1*k,-.1,1.95),(x+.15+.2*k,-.35,2.4),(x-.05+.25*k,-.3,2.68)],.15,'#5d8061',n=9,taper=lambda t:1-.8*t)
            for q in range(5): ball(.035,(x+.13+.05*q,.2-.12*q,1.32+.25*q),'#cfe8b8',n=6)
    K=['eye','bars','wave','text','eye','wave']
    for k in range(6): crt((.35+(k%3)*1.06,2.5,2.0+(k//3)*.9),0,[G,'#fff','#ff4fd0',G,'#ffcf3f',G][k],K[k])
    box((3.4,.75,.1),(1.4,2.5,1.5),'#28332d',bev=.03); 
    for x in(-.2,3.0): box((.1,.6,1.5),(x,2.5,.75),'#28332d',bev=0)
    for k in range(3): box((.7,.6,.55),(.45+k*1.0,2.5,.32),'#4a3a28' if k%2 else '#7a6a48',bev=.02)
    with node('swirl',(-3.86,-.25,2.05),move=[dict(t='spin',ax='x',s=.6)],poke='spin'):
        for q in range(6):
            r=.18+q*.17; tube([(-3.86,-.25+(r+.055*math.sin(3*a+q))*math.cos(a),2.05+(r+.055*math.sin(3*a+q))*math.sin(a)) for a in [2*math.pi*i/40 for i in range(40)]],.058,['#ff4fd0','#ffcf3f',G,'#3fd0ff','#ff4fd0','#ffcf3f'][q],n=6,closed=True,glow=1.7)
    with at((1.15,-1.25,0)):
        box((2.3,.95,.1),(0,0,1.0),'#8a5a34',bev=.025); 
        for x in(-1.0,1.0):
            for y in(-.36,.36): box((.1,.1,.98),(x,y,.49),'#28332d',bev=0)
        box((2.1,.8,.06),(0,0,.4),'#28332d',bev=.02); box((.8,.5,.4),(-.55,0,.63),'#4c6b3a',bev=.03); box((.6,.5,.3),(.5,0,.58),'#7a6a48',bev=.03)
    with node('gun',(1.15,-1.3,1.99),move=[dict(t='bob',a=.05,s=1.6),dict(t='swing',ax='z',a=.18,s=.7)],poke='spin'):
        with at((1.15,-1.3,1.99),(0,0,90)):
            box((.17,1.0,.2),(0,-.06,.17),'#39443e',bev=.03); box((.13,.72,.07),(0,-.16,.3),'#4d5a53',bev=.015); box((.14,.24,.46),(0,.28,-.12),'#2b332f',(16,0,0),bev=.03); tube([(0,.13,.06),(0,.02,-.06),(0,-.1,.04)],.018,'#2b332f',n=6); cyl(.055,.24,(0,-.62,.17),'#2b332f',(90,0,0),n=14)
            for (dy,dz,r,h,c) in[(-.72,.16,.085,.4,G),(-1.12,.16,.06,.22,'#ffcf3f')]: cyl(r,h,(0,dy,dz),c,(90,0,0),n=16,glow=1.6)
            box((.13,.36,.13),(0,-.02,.52),'#ff4fd0',bev=.03,glow=1.6); box((.09,.17,.42),(0,.42,-.62),'#3fd0ff',(8,0,0),bev=.02,glow=1.6); box((.07,.3,.08),(0,-.35,-.17),'#ffcf3f',bev=.02,glow=1.6)
            for (a,b) in[((0,-.1,.3),(0,-.04,.44)),((0,-.48,.16),(0,-.54,.16)),((0,.38,-.3),(0,.41,-.42))]: cap(a,b,.012,'#ffffff',glow=3,n=4)
    person((-1.25,-1.55,.06),42,1.12,skin='#e6b48f',sleeve='#2a3446',pants='#232c3c',shoe='#0f1118',hand='long',head_=agenthead,torso=lambda:suit(jacket='#2a3446',tie='#00c936'),legs=RUN,arms=SWINGARMS,lean=14,name='agent',look=-8)
    person((2.95,.3,.05),-30,1.12,skin='#e0ac86',sleeve='#e8f1ea',pants='#e0ac86',shoe='#9fd8b8',head_=subjecthead,torso=gown,arms=[((-.24,0,.38),(-.42,-.12,.32),(-.44,-.34,.36)),((.24,0,.38),(.42,-.12,.32),(.44,-.34,.36))],name='subject')
    with node('arc',(2.9,-.5,1.2),move=[dict(t='glow',a=.6,s=17)],poke='flash'):
        for s in range(3):
            P=[]; 
            for i in range(12): t=i/11; P.append((2.42+.92*t+(0 if i in(0,11) else R.uniform(-.06,.06)),-.32-.5*t-.3*math.sin(math.pi*t),1.16+.3*math.sin(math.pi*t)*(s-.6)+(0 if i in(0,11) else R.uniform(-.13,.13))))
            tube(P,.022,'#d9fff0' if s==1 else G,n=5,glow=6)
    barrel(3.5,-1.45,.04,.92,'#3f8a4a','#e8f0dc','#1f7a3c'); metalcrate(3.35,2.35,.04,.85,8,'#8fa39a','#5a6b62')
    with node('mimic',(2.75,-2.25,.05),move=[dict(t='hop',a=.09,s=4.2,squash=1),dict(t='swing',ax='z',a=.09,s=2.1)],poke='jump'):
        with at((2.75,-2.25,.22),(0,0,14)):
            crate(0,0,0,.8,0); 
            with joint('mimic.lid',(0,.38,.82),[dict(t='swing',ax='x',a=.16,s=4.2)]):
                with at((0,.4,.8),(-24,0,0)): box((.84,.82,.13),(0,-.41,.08),'#9a5f2c',bev=.03); box((.6,.6,.05),(0,-.41,.155),'#c98a4a',bev=.01); [lathe([(.045,0),(0,.12)],(x,-.79,.03),'#fffaf0',rot=(180,0,0),n=6,angle=10) for x in(-.3,-.15,0,.15,.3)]
                for k in(-1,1): cap((k*.17,-.02,1.1),(k*.19,-.12,1.3),.03,'#9a5f2c',n=7); ball(.1,(k*.19,-.14,1.36),'#ffffff',n=14); ball(.05,(k*.185,-.225,1.36),INK,n=10)
            box((.66,.66,.04),(0,0,.79),'#5a1420',bev=0); [lathe([(.045,0),(0,.12)],(x,-.4,.8),'#fffaf0',n=6,angle=10) for x in(-.22,-.07,.08,.23)]; lock([(0,-.1,.82),(.05,-.4,.86),(.09,-.6,.76),(.1,-.68,.6)],.09,'#ff5f8a',tip=.6)
            for k in(-1,1): cap((k*.24,-.05,.04),(k*.27,-.08,-.12),.055,'#5d8061',n=8); soft((.17,.26,.1),(k*.27,-.13,-.14),'#5d8061',p=2.6,n=12)
    lamp('POINT',(-2.4,-.1,1.6),60,G,.6); lamp('AREA',(.8,-1.2,3.5),230,'#e2ffe8',4); lamp('POINT',(1.4,1.7,2.4),16,'#a8ffc0',.5); lamp('POINT',(-3.3,-.25,2.05),14,'#ff4fd0',.5); lamp('POINT',(2.8,-.5,1.6),12,'#9dffd0',.2)
