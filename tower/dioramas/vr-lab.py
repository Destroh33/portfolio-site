from props import *

def build():
    world('#bfe4ef',.75,'#fff0d8',2.6)
    room('#d9efe9','#eef4f1',side='#c4e4de',name='CROSS MOVEMENT DISORDERS LAB',sign='#1b4fd1')
    for i in range(5): box((.03,.02,3.7),(-4+1.6*(i+1)-.0,2.96,1.85),'#c2dcd6',bev=0)
    box((7.98,.05,.14),(0,2.95,.09),'#1b4fd1',bev=0); box((.05,4.62,.14),(-3.95,.66,.09),'#1b4fd1',bev=0)
    box((7.7,1.7,.05),(0,-1.45,.045),'#1b4fd1',bev=.02); box((7.7,.07,.02),(0,-.68,.08),'#ffd23f',bev=0); box((7.7,.07,.02),(0,-2.22,.08),'#ffd23f',bev=0)
    for i in range(10):
        x=-3.45+i*.72; y=-1.45+(.2 if i%2 else -.2)
        with node('step%d'%i,(x,y,.09),move=[dict(t='chase',i=i,n=10,s=1.6)],poke='boost'):
            ball(.12,(x+.06,y,.085),'#ffd23f',(1.35,.75,.12),n=14,glow=2.2); ball(.075,(x-.16,y,.085),'#ffd23f',(1.1,.8,.16),n=12,glow=2.2)
    X=1.55
    for y in(-2.35,-.55): cap((X,y,.08),(X,y,2.45),.035,'#ff5fa8',glow=4,n=8)
    cap((X,-2.35,2.45),(X,-.55,2.45),.035,'#ff5fa8',glow=4,n=8)
    def wire(c,s):
        for a in(-1,1):
            for b in(-1,1):
                cap((c[0]-s[0],c[1]+a*s[1],c[2]+b*s[2]),(c[0]+s[0],c[1]+a*s[1],c[2]+b*s[2]),.016,'#ff5fa8',glow=3.5,n=6); cap((c[0]+a*s[0],c[1]-s[1],c[2]+b*s[2]),(c[0]+a*s[0],c[1]+s[1],c[2]+b*s[2]),.016,'#ff5fa8',glow=3.5,n=6); cap((c[0]+a*s[0],c[1]+b*s[1],c[2]-s[2]),(c[0]+a*s[0],c[1]+b*s[1],c[2]+s[2]),.016,'#ff5fa8',glow=3.5,n=6)
    wire((2.9,-1.95,.38),(.24,.2,.3)); wire((3.42,-.92,.27),(.18,.18,.2))
    def visor():
        head('#e8b894'); shorthair('#d9d4cf',0); soft((.5,.24,.27),(0,-.26,.03),'#fbfcff',p=4); soft((.42,.05,.19),(0,-.375,.03),'#20243a',p=4); [ball(.02,(x,-.402,z),'#3fd0ff',n=6,glow=4) for x in(-.15,.15) for z in(-.03,.09)]
        for k in(-1,1): box((.03,.44,.07),(k*.296,-.02,.05),'#2a2e45',bev=.01)
        tube([(-.08+.16*i/8,-.262,-.155-.03*math.sin(math.pi*i/8)) for i in range(9)],.012,'#8a4a3a',n=5); [ball(.035,p,'#ffffff',n=8,glow=3) for p in[(0,-.08,.37),(.2,.02,.33),(-.2,.02,.33)]]
    mk=lambda: ball(.035,(0,-.09,.03),'#ffffff',n=8,glow=3)
    person((-.35,-1.45,.07),62,1.36,skin='#e8b894',shirt='#ff7a4d',pants='#24305e',legs=STRIDE,arms=SWINGARMS,lean=5,head_=visor,extra=dict(l=mk,r=mk),name='walker')
    for y in(-2.75,2.35): cap((-3.95,y,3.35),(3.9,y,3.35),.05,'#aeb8c4',n=8)
    for x in(-3.6,0,3.6): cap((x,-2.75,3.35),(x,2.35,3.35),.04,'#aeb8c4',n=8)
    for (x,y,a) in[(-3.6,-2.7,35),(0,-2.7,90),(3.6,-2.7,145),(-3.6,2.2,-35),(0,2.2,-90),(3.6,2.2,-145)]: mocapcam((x,y,3.12),a)
    with at((-1.7,1.95,0)):
        box((3.0,.95,.08),(0,.2,.95),'#ffffff',bev=.03)
        for x in(-1.35,1.35): box((.08,.8,.92),(x,.2,.48),'#aeb8c4',bev=.01)
        for x,yaw in((-.75,8),(.45,-6)):
            with at((x,.45,1.02),(0,0,yaw)):
                box((.95,.07,.62),(0,0,.5),'#1a1d2e',bev=.03); box((.86,.02,.53),(0,-.04,.5),'#12386b',bev=0,glow=.8); box((.08,.06,.24),(0,.05,.12),'#1a1d2e',bev=0); box((.36,.24,.03),(0,.03,.02),'#1a1d2e',bev=.01)
                if x<0:
                    tube([(-.38+.76*i/22,-.06,.5+.15*math.sin(i*.9)*math.cos(i*.31)) for i in range(23)],.014,'#4dffc3',n=5,glow=4); tube([(-.38+.76*i/22,-.06,.36+.07*math.sin(i*1.3)) for i in range(23)],.012,'#ffd23f',n=5,glow=3)
                else:
                    for k in range(7): box((.07,.02,.08+.05*(k*3%7)),(-.32+k*.105,-.06,.29+.025*(k*3%7)),['#ff5fa8','#ffd23f','#3fd0ff'][k%3],bev=0,glow=2.5)
        box((.6,.2,.03),(-.6,-.05,1.0),'#dfe5ea',bev=.01); cyl(.06,.14,(1.2,0,1.06),'#ff7a4d',n=12)
        cyl(.24,.09,(-.1,-.62,.55),'#1b4fd1',n=18,bev=.02); cyl(.035,.5,(-.1,-.62,.28),'#6b7380',n=8); cyl(.24,.05,(-.1,-.62,.05),'#6b7380',n=18)
    with at((-3.93,.6,1.9),(0,0,90)):
        box((2.0,.05,1.2),(0,0,0),'#ffffff',bev=.02)
        tube([(-.8+1.5*i/16,-.05,-.3+.55*(i/16)**1.7+.05*math.sin(i)) for i in range(17)],.017,'#1b4fd1',n=5); 
        for k in range(4): ball(.05,(-.7+k*.42,-.05,.32-.06*(k%2)),'#ff5fa8',(1,.4,1),n=10)
    cyl(.24,.42,(3.3,2.3,.25),'#ff7a4d',r2=.3,n=16)
    for a in range(9): 
        an=a*.7; tube([(3.3+math.cos(an)*q*.5,2.3+math.sin(an)*q*.42,.45+1.0*q*(1.25-.5*q)) for q in[0,.3,.6,.85,1]],.07,'#2f9d6a',n=5,taper=lambda t:.35+1.6*t*(1-t)*1.6)
    with at((1.7,2.2,0)):
        box((1.3,.6,1.5),(0,.35,.78),'#f7fafb',bev=.03)
        for k in range(3): box((1.18,.02,.42),(0,.04,.35+k*.46),'#e3ecee',bev=0); 
        for k in range(3): box((.3,.03,.04),(0,.02,.45+k*.46),'#1b4fd1',bev=0)
        for k,c in enumerate(['#ff7a4d','#ffd23f','#3fd0ff']): ball(.13,(-.4+k*.38,.3,1.66),c,n=14)
    lamp('AREA',(0,-.5,3.6),130,'#f2fbff',6); lamp('POINT',(1.7,-1.4,1.3),14,'#ff5fa8',.4)

