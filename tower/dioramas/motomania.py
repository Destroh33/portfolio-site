from props import *

def build():
    loop=[[round(x,3),round(y,3),.07] for x,y,_ in oval(3.05,2.0,120)]
    world('#7fa6ff',.55,'#ffcf8a',3.4)
    room('#4a3fc4','#f3b32a',side='#3a35ad',name='MOTOMANIA ARCADE',sign='#16215a')
    for i in range(9):
        z0=.55+i*.29; r=1.55; zc=1.75
        d=abs(z0+.1-zc)
        if d<r: 
            w=2*math.sqrt(r*r-d*d); box((w,.05,.23-.017*(8-i)),(.9,2.93,z0+.1),('#ff5a3c','#ff6a3a','#ff7a38','#ff8a36','#ff9a34','#ffa832','#ffb634','#ffc43a','#ffd34a')[i],bev=0,glow=1.6)
    poly([(-4,0),(-4,1.0),(-3.1,1.5),(-2.3,.95),(-1.5,1.25),(-.6,.7),(.4,.95),(1.5,.6),(2.5,1.15),(3.3,.8),(4,1.1),(4,0)],.06,(0,2.95,0),'#231f78',(90,0,0))
    box((8,6,.03),(0,0,.02),'#ef9f27',bev=0)
    P=oval(3.05,2.0); 
    ribbon(P,1.5,'#f7f1e6',z=.05); 
    N=len(P)
    for off in(-.68,.68):
        for i in range(0,N):
            seg=[P[i],P[(i+1)%N]]
            t=(Vector(seg[1])-Vector(P[i-1])).normalized(); s=Vector((-t.y,t.x,0))
            mid=(Vector(seg[0])+Vector(seg[1]))/2+s*off; L=(Vector(seg[1])-Vector(seg[0])).length
            box((L*(1.27 if off<0 else 1.0),.17,.07),(mid.x,mid.y,.07+.003*(i%4)),'#e8382f' if (i//2)%2 else '#fff6e8',(0,0,math.degrees(math.atan2(t.y,t.x))),bev=.015)
    ribbon(P,1.22,'#2b2d45',z=.06)
    for i in range(0,N,4): 
        t=(Vector(P[(i+1)%N])-Vector(P[i-1])).normalized(); box((.24,.05,.012),(P[i][0],P[i][1],.068),'#ffd21f',(0,0,math.degrees(math.atan2(t.y,t.x))),bev=0)
    for i in range(8):
        for j in range(3): box((.15,.15,.012),(-1.2+j*.15,-2.0-.53+i*.15,.072),('#ffffff' if (i+j)%2 else '#11121c'),bev=0)
    for y in(-2.95,-1.12): cyl(.06,2.0,(-1.05,y,1.0),'#e8382f',n=10)
    box((.16,2.1,.5),(-1.05,-2.03,2.05),'#ffd21f',bev=.03)
    with at((-.95,-2.03,1.93),(0,0,90)): text('START',.66,(0,-.012,.03),'#16215a',align='CENTER',ext=.004,space=1.12)
    for x in(-3.5,-1.6): cyl(.05,1.2,(x,2.6,.6),'#dfe4f5',n=8)
    box((2.35,.14,1.75),(-2.55,2.6,1.98),'#0d1330',bev=.05); box((2.2,.02,.36),(-2.55,2.52,2.6),'#ffd21f',bev=0,glow=1.3)
    text('BEST LAPS',.55,(-2.55,2.5,2.49),'#0d1330',align='CENTER',ext=.01)
    for i,(n,t,c) in enumerate([('1','KT','#ffd21f'),('2','GHOST','#7fe3ff'),('3','YOU?','#ff7ab8')]):
        text(n,.55,(-3.55,2.5,2.1-i*.36),c,ext=.01,glow=2); text(t,.55,(-3.2,2.5,2.1-i*.36),'#e9f0ff',ext=.01,glow=1.5); box((.55,.02,.1),(-1.85,2.51,2.18-i*.36),c,bev=0,glow=1.5)
    for r in range(3):
        box((2.6,.34,.22*(r+1)),(.35,.15+r*.34,.11*(r+1)+.04),'#e9e2f7' if r%2 else '#ffffff',bev=.02)
        for k in range(8):
            if R.random()<.86:
                x=-.75+k*.32+R.uniform(-.05,.05); c=R.choice(['#e8382f','#2f6bff','#ffd21f','#ff7ab8','#22b8a0','#ffffff']); z=.22*(r+1)+.04
                sk=R.choice(['#f0c29a','#9a6240','#d99a6c','#7d4e34']); y=.12+r*.34; soft((.17,.14,.24),(x,y,z+.12),c,p=2.6,n=12); soft((.18,.17,.18),(x,y,z+.31),sk,p=2.6,n=12); soft((.195,.18,.1),(x,y+.012,z+.375),R.choice(['#2a1c18','#5a3420','#d9a04a','#17131d']),p=2.5,n=12); [ball(.013,(x+q*.036,y-.082,z+.31),INK,n=6) for q in(-1,1)]
    for (x,y,h) in [(3.55,-2.75,3),(3.2,-2.8,2),(3.65,-2.35,2),(-3.6,2.6,3),(3.7,2.6,3),(1.9,-.15,2)]:
        for k in range(h): tube([(x+.17*math.cos(a),y+.17*math.sin(a),.12+k*.17) for a in [2*math.pi*i/14 for i in range(14)]],.085,'#e8382f' if k%2 else '#f7f1e6',n=7,closed=True)
    for (x,y,h) in[(-2.0,.45,1.5),(-1.6,.0,1.05)]:
        tube([(x+.12*math.sin(t*2),y,h*t) for t in [i/6 for i in range(7)]],.07,'#8a4a2c',taper=lambda t:1-.4*t)
        for a in range(7):
            an=a*2*math.pi/7; tube([(x+.11+math.cos(an)*q*.62,y+math.sin(an)*q*.62,h+.12*math.sin(q*3)-.45*q*q) for q in [0,.25,.5,.75,1]],.09,'#1fae7a',n=5,taper=lambda t:1.05-t)
    with node('bike',move=[dict(t='path',pts=loop,s=2.6,off=9.6,face=1,bank=1.1,lane=.18)],poke='boost',travels=True,place=(0,-2.0,.07)): bike()
    with node('ghost',move=[dict(t='path',pts=loop,s=2.6,off=12.6,face=1,bank=1.1,lane=-.22)],travels=True,place=(2.2,-1.9,.07),see=.5):
        with at((0,0,0)): bike('#7fe3ff','#3aa8d8','#c8f4ff','#a8ecff','#d8f8ff',glow=1.0)
    lamp('AREA',(0,-1,3.55),110,'#ffe2b0',5); lamp('POINT',(.9,2.2,1.8),45,'#ff7a3c',.5); lamp('POINT',(3.4,-2.2,3.2),30,'#ff9ad0',.6)
