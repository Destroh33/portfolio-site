from props import *

def build():
    world('#bfe8ff',.85,'#fff0c4',3.4)
    room('#6cc9f7','#6fce4e',side='#5abcf0',name='SUNSHINE AND RAINBOWS',sign='#e8448f')
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=34,y_segments=26,size=1)
    for v in bm.verts:
        x,y=v.co.x*4,v.co.y*3; e=min(1,(1-abs(v.co.x))*6,(1-abs(v.co.y))*6); v.co=(x,y,.05+e*(.1+.09*math.sin(x*1.3+y)+.08*math.cos(y*1.7-x*.6)))
    add(bm,lambda co,p:'#7bdc55' if (int((co.x+8)*1.1)+int((co.y+6)*1.1))%2 else '#67c948',0,True)
    for i,c in enumerate(['#ff4f5e','#ff9a3a','#ffe14a','#5fdc6a','#3fb8ff','#a86bff']):
        r=2.55-i*.17; tube([(-.1+r*math.cos(t),2.35,.1+r*math.sin(t)) for t in [math.pi*k/28 for k in range(29)]],.088,c,n=9)
    cloud(-2.55,2.25,.42,1.05); cloud(2.4,2.25,.42,1.05); cloud(.6,2.8,3.15,.7); cloud(3.0,2.8,2.75,.8); 
    with at((-3.75,-.6,2.5),(0,0,90)): cloud(0,0,0,.95)
    with at((-2.35,2.72,2.72)):
        cyl(.55,.16,(0,0,0),'#ffd23f',(90,0,0),n=36,bev=.05,glow=1.2)
        for k in range(12): a=k*math.pi/6; cap((.68*math.cos(a),0,.68*math.sin(a)),(.86*math.cos(a),0,.86*math.sin(a)),.055,'#ffb52a',glow=1.2)
        for s in(-1,1): ball(.05,(s*.18,-.1,.09),'#5a3210',(1,.5,1.4),n=8)
        tube([(.24*math.cos(a),-.1,.0+.24*math.sin(a)) for a in [math.pi+.3+i*(math.pi-.6)/8 for i in range(9)]],.028,'#5a3210',n=5)
    for (x,y,s,c) in[(-3.1,.9,1.0,'#ff7ab8'),(-2.5,1.6,.75,'#b98bff'),(3.2,.7,1.05,'#ffb03a'),(2.55,1.45,.7,'#ff7ab8')]:
        cap((x,y,.1),(x,y,.8*s),.07*s,'#fff6ea'); 
        for k in range(3): cyl(.48*s-(k*.12*s),.42*s,(x,y,(.85+k*.3)*s),c if k%2==0 else '#ffffff',r2=(.2-.06*k)*s,n=16)
    for (x,y,h,c) in[(-3.5,-.6,1.25,'#35c6ff'),(3.55,-1.0,1.35,'#ff4f7b'),(3.1,-2.4,.9,'#b06bff'),(-1.65,1.2,.95,'#ffd23f')]:
        cap((x,y,.1),(x,y,h),.03,'#ffffff'); 
        with at((x,y,h+.2),(0,0,18)):
            cyl(.27,.1,(0,0,0),c,(90,0,0),n=24,bev=.025); tube([(q*.23*math.cos(q*9),-.065,q*.23*math.sin(q*9)) for q in [i/22 for i in range(23)]],.022,'#ffffff',n=5)
    with at((-2.55,-1.95,.14)):
        cyl(.3,.42,(0,0,.21),'#35c6ff',r2=.42,n=14); 
        for k,(r,z) in enumerate([(.45,.5),(.35,.7),(.23,.88)]): ball(r,(0,0,z),'#ffb3d6',(1,1,.5),n=18)
        ball(.1,(0,0,1.05),'#ff3d5a',n=12)
        for k in range(14): a=R.uniform(0,6.28);q=R.uniform(.2,.42); cap((q*math.cos(a),q*math.sin(a),.74-.55*q),(q*math.cos(a)+.05,q*math.sin(a)+.03,.74-.55*q),.016,R.choice(['#ffd23f','#35c6ff','#ffffff','#7ee05a']),n=5)
    with at((2.35,-1.9,.12),(0,0,18)): 
        box((.62,.62,.5),(0,0,.25),'#ff4f5e',bev=.03); box((.68,.68,.14),(0,0,.54),'#ff4f5e',bev=.03); box((.13,.695,.62),(0,0,.31),'#ffffff',bev=.01),box((.695,.13,.62),(0,0,.31),'#ffffff',bev=.01)
        for s in(-1,1): tube([(s*.02,0,.62),(s*.2,0,.82),(s*.3,0,.72),(s*.02,0,.64)],.04,'#ffffff',n=6)
    for k in range(34):
        x,y=R.uniform(-3.7,3.7),R.uniform(-2.8,1.9)
        if abs(x)<1.1 and -2.4<y<0: continue
        z=.12; c=R.choice(['#ffffff','#ffd23f','#ff9ccb']); cap((x,y,z),(x,y,z+.13),.012,'#3f9f3a',n=4); 
        for a in range(5): ball(.034,(x+.05*math.cos(a*1.257),y+.05*math.sin(a*1.257),z+.15),c,(1,1,.5),n=6)
        ball(.028,(x,y,z+.165),'#ffb52a',n=6)
    for (x,y,r) in[(-1.4,-2.5,20),(1.05,-2.45,-35),(.9,.55,70)]: candy(x,y,.17,1.1,r,{20:'#ff4f7b',-35:'#35c6ff',70:'#ffb03a'}[r])
    with node('axolotl',(-.35,-1.35,.16),move=[dict(t='hop',a=.16,s=2.3,squash=1)],poke='jump'):
        with at((-.35,-1.35,.16),(0,0,22),1.12): axolotl()
    with node('pinata',(1.5,-.85,3.62),move=[dict(t='swing',ax='y',a=.13,s=1.7)],poke='shake'):
        cap((1.5,-.85,3.62),(1.5,-.85,2.35),.014,'#ffffff',n=5)
        with at((1.5,-.85,1.98),(0,0,18),1.05): pinata()
    for k in range(18): 
        a=R.uniform(0,6.28);q=R.uniform(.3,1.0); box((.1,.05,.05),(1.5+q*math.cos(a),-.85+q*math.sin(a)*.8,.2),R.choice(['#ff4f7b','#ffd23f','#35c6ff','#7ee05a','#b06bff']),(R.uniform(0,40),0,R.uniform(0,180)),bev=.015)
    with at((-3.955,-1.15,0),(0,0,90)):
        poly([(-.32,0),(-.42,.5),(-.18,.72),(-.3,1.15),(-.02,1.55),(.1,1.1),(.34,.9),(.2,.45),(.4,.0)],.03,(0,0,0),'#2a1214',(90,0,0)); poly([(-.2,0),(-.27,.45),(-.08,.7),(-.16,1.05),(-.01,1.3),(.03,1.0),(.18,.8),(.08,.42),(.24,0)],.035,(0,-.01,0),'#ff2a1f',(90,0,0),glow=2.2)
    lamp('AREA',(0,-1,3.55),130,'#fff8e6',5.5); lamp('POINT',(-3.5,-1.15,.7),9,'#ff2a1f',.2)

