from props import *

def fire(x,y,z,s,seed=0):
    for k,(c,g,r) in enumerate([('#ff5a1f',2.2,.3),('#ff9a2a',3,.22),('#ffe08a',4.5,.13)]):
        tube([(x+(k-1)*.03*s,y-.05*k*s,z),(x+.04*s*math.sin(k+seed),y-.05*k*s,z+.32*s),(x-.03*s,y-.05*k*s,z+(.85-.17*k)*s)],r*s,c,n=9,glow=g,taper=lambda t:(math.sin(math.pi*min(1,t*.8+.28)))*(1.02-t)+.02)
def build():
    world('#a8d8d8',.6,'#fff0d0',3.0,az=-26,el=40)
    room('#5fb3a8','#c9c3b4',side='#4a9c93',name='ONE IN THE CHAMBER',sign='#d9541e')
    for i in range(4):
        for j in range(3): box((1.94,1.94,.03),(-3+i*2,-2+j*2,.03),'#d6d0c0' if (i+j)%2 else '#cbc4b2',bev=.015)
    for i in range(27): box((.17,.025,.36),(-3.9+i*.3,2.955,.32),'#ffc42e' if i%2 else '#2a2a30',(0,24,0),bev=0)
    for (z,c,r) in[(3.3,'#d9541e',.11),(3.02,'#e8e2d2',.08)]: cap((-3.9,2.75,z),(3.9,2.75,z),r,c); cap((-3.75,2.7,z),(-3.75,-2.9,z),r,c)
    for x in(-2,1,3.3): box((.16,.2,.62),(x,2.8,3.15),'#3a4a4c',bev=.02)
    with at((.55,2.92,2.25)):
        box((2.1,.07,.75),(0,0,0),'#fff6e6',bev=.03); text('1 SHOT',.95,(0,-.05,-.2),'#d9541e',align='CENTER')
    P=[(-1.28,-1.465,1.234),(2.96,.49,1.3),(1.2,2.75,1.38),(-.35,1.05,1.18)]
    for a,b in zip(P[:-1],P[1:]):
        a=Vector(a);b=Vector(b); n=int((b-a).length/.2)
        for i in range(1,n): c=a.lerp(b,i/n); d=(b-a).normalized()*.05; cap(tuple(c-d),tuple(c+d),.018,'#ff3d2a',glow=4,n=5)
    for q in P[1:3]: 
        for k in range(8): a=k*math.pi/4; cap((q[0],q[1],q[2]),(q[0]-.2*abs(math.cos(a))*(1 if q is P[1] else .2),q[1]-(.2 if q is P[2] else .1)+.22*math.sin(a)*(q is P[1]),q[2]+.24*math.sin(a+.4)),.014,'#ffe08a',glow=5,n=4)
    box((.1,1.0,1.0),(3.2,.6,1.32),'#7a8a8c',(0,0,0),bev=.03); cyl(.05,.85,(3.2,.6,.42),'#33474b',n=8)
    with node('bullet',(0,0,0),move=[dict(t='path',pts=[list(p) for p in P],s=4.2,face=1,hold=1.1,fires='shooter.r',ax=[.42,-.906,0])],poke='boost',travels=True,place=(.95,-.44,1.27),see=1):
        with at((0,0,0),(0,90,0)): cyl(.07,.2,(0,0,-.04),'#ffc42e',n=14); cyl(.07,.14,(0,0,.13),'#e08a2a',r2=.016,n=14)
    jump=dict(shirt='#ff8432',sleeve='#ff8432',pants='#ef7424',hand='long',skin='#e9c3dc',shoe='#e9c3dc',head_=axohead)
    def aim():
        with at((0,0,-.04),(0,0,-70),1.0): revolver()
    person((-2.7,-2.05,.05),95,1.2,arms=[((-.25,0,.4),(-.36,-.16,.2),(-.06,-.44,.23)),((.25,0,.4),(.3,-.25,.25),(.12,-.5,.27))],name='shooter',look=-52,extra=dict(r=aim),**jump)
    with node('blast',(-.35,1.05,.9),move=[dict(t='pulse',a=.03,s=2.2)],poke='burst'):
        for (x,y,z,r,c,g) in[(-.35,1.05,.95,.5,'#fff0b8',5),(.05,1.0,.8,.38,'#ffb73a',3.2),(-.75,1.05,.8,.38,'#ff9a2a',3),(-.35,1.1,1.45,.36,'#ffb73a',3),(-.05,1.0,1.3,.28,'#ff7a1f',2.4),(-.7,1.0,1.3,.3,'#ff7a1f',2.4),(-.35,.75,.55,.34,'#ff7a1f',2.4)]: ball(r,(x,y,z),c,lump=.17,glow=g)
        for k in range(12): a=k*math.pi/6; cap((-.35+.62*math.cos(a),.75,1.0+.62*math.sin(a)),(-.35+(1.0+.2*(k%2))*math.cos(a),.6,1.0+(1.0+.2*(k%2))*math.sin(a)),.022,'#ffe08a',glow=4,n=5)
    with node('shards',(-.35,1.05,1.0),move=[dict(t='pulse',a=.05,s=1.1)],poke='burst'):
        for k in(0,1,2,3,4,6,7,8,9,10):
            a=k*2*math.pi/11+.2; q=1.18+.25*(k%3); box((.34,.05,.42),(-.35+q*math.cos(a),.8-.2*(k%2),max(.3,1.05+q*.8*math.sin(a))),['#d9382a','#b52c22','#8a8f94'][k%3],(R.uniform(0,90),R.uniform(0,90),R.uniform(0,90)),bev=.012)
    poly([(.9*math.cos(a)*(1+.16*math.sin(3*a)),.56*math.sin(a)*(1+.2*math.cos(2*a))) for a in [2*math.pi*i/26 for i in range(26)]],.02,(.85,.1,.045),'#17131c')
    with node('fire1',(.35,.25,.06),move=[dict(t='pulse',a=.09,s=7)]): fire(.35,.25,.06,.8)
    with node('fire2',(.9,.0,.06),move=[dict(t='pulse',a=.1,s=8.3)]): fire(.9,.0,.06,.6,2)
    barrel(1.75,.35,.045,1.02,label='#ff8f2e'); barrel(2.3,-.25,.045,1.02,label='#ff8f2e')
    st=dict(skin='#c9cdd2',sleeve='#23222c',pants='#1c1b24',shoe='#0f0e14',hand='long',head_=storkhead)
    person((1.9,1.15,.05),-32,1.2,torso=suit,name='guard',arms=[((-.25,0,.4),(-.42,-.05,.44),(-.45,-.1,.74)),((.25,0,.4),(.42,-.05,.44),(.45,-.1,.74))],**st)
    person((2.45,2.3,.05),6,1.12,torso=lambda:suit(jacket='#3a2a3c',tie='#ffc53a'),name='boss',arms=[((-.25,0,.4),(-.4,-.12,.26),(-.12,-.3,.3)),((.25,0,.4),(.42,.0,.44),(.42,-.14,.7))],sync=1.4,**st)
    with at((-2.95,2.12,.04)):
        k='#c8d4d2'
        for x in[-.9+.225*i for i in range(9)]: cyl(.032,2.3,(x,-.62,1.15),k,n=8)
        for y in[-.62+.24*i for i in range(6)]: cyl(.032,2.3,(.9,y,1.15),k,n=8)
        for z in(.06,2.3): box((1.95,.1,.1),(0,-.62,z),'#33474b',bev=.02); box((.1,1.4,.1),(.9,.05,z),'#33474b',bev=.02)
        box((.16,.14,.24),(.1,-.66,1.1),'#ffc53a',bev=.03)
        person((0,-.15,.0),0,.85,name='friend',arms=[((-.25,0,.4),(-.38,-.3,.24),(-.265,-.5,.3)),((.25,0,.4),(.38,-.3,.24),(.265,-.5,.3))],sync=2,**jump)
    crate(-3.4,.55,.05,.85,6); crate(-3.35,.6,.9,.6,-14); metalcrate(-3.5,-.45,.05,.72,-5); crate(3.4,2.4,.05,.95,12); extinguisher(.2,-1.75,.05,.95,30); trophy(3.05,-2.2,.03,name='cup')
    lamp('POINT',(-.35,.2,1.1),60,'#ff9a3a',.4); lamp('AREA',(0,-1,3.55),130,'#fff4e0',5)
