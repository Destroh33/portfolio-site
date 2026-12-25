from props import *

def fighter(body,trim,eng):
    tube([(-.75,0,0),(-.4,0,.03),(.15,0,.02),(.8,0,-.02),(1.15,0,-.04)],.2,body,n=10,taper=lambda t:(.75+.5*t if t<.35 else 1.05-1.0*(t-.35)))
    ball(.17,(.1,0,.16),'#8fd8ff',(1.7,.85,.8),n=16,glow=.7)
    for s in(-1,1):
        poly([(-.6,0),(.25,0),(-.12,s*.95),(-.6,s*1.02)],.05,(0,s*.1,-.02),trim,(s*9,0,0),bev=.008); poly([(-.45,0),(.0,0),(-.3,s*.5),(-.5,s*.52)],.045,(-.15,s*.1,.05),body,(s*38,0,0),bev=.008)
        cap((-.35,s*1.06,.15),(.45,s*1.06,.15),.035,'#5a6078',n=8); ball(.045,(.48,s*1.06,.15),eng,n=8,glow=5)
        cyl(.11,.42,(-.68,s*.2,.02),'#5a6078',(0,90,0),n=12); cyl(.09,.05,(-.9,s*.2,.02),eng,(0,90,0),n=12,glow=6); cyl(.075,.5,(-1.14,s*.2,.02),eng,(0,-90,0),r2=.005,n=10,glow=3)
def build():
    world('#5a6ac8',.35,'#ffe0c0',2.6,az=-35,el=30)
    room('#2a2f86','#20256b',side='#232877',name='REBEL STARS',sign='#ffb02e',slab='#c4c6de')
    for k in range(150):
        r=R.uniform(.012,.032); c=R.choice(['#ffffff','#ffe9c0','#bcd4ff'])
        if k%3: ball(r,(R.uniform(-3.9,3.9),2.95,R.uniform(.2,3.6)),c,(1,.4,1),n=6,glow=3)
        else: ball(r,(-3.95,R.uniform(-1.6,2.9),R.uniform(.2,3.6)),c,(.4,1,1),n=6,glow=3)
    with at((1.85,.95,-1.35)):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=66,radius=2.4); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,1.37),plane_no=(0,0,1),clear_inner=True)
        add(bm,lambda co,p:['#ff8a4a','#ffab5e','#e8643c','#ffc27a','#d9543a'][int(p.center.z*4.2+.02)%5],0,True,GM[-1])
    for (x,y,z,s) in[(-3.1,1.9,1.0,.55),(-3.4,-.2,2.75,.34),(-1.9,2.3,2.85,.3),(-.6,-2.35,.5,.36),(3.3,-2.3,.55,.36),(1.0,-2.5,.32,.22)]: ball(s,(x,y,z),R.choice(['#7a6f94','#8f83a8','#6a608a']),(1.2,1,.85),(R.uniform(0,90),R.uniform(0,90),0),lump=.16)
    loop=[]
    for i in range(48): a=2*math.pi*i/48; loop.append([round(2.2*math.cos(a)+.05,3),round(1.75*math.sin(a)-.55,3),round(2.0+.62*math.sin(a)+.12*math.sin(2*a),3)])
    with node('hero',(0,0,0),move=[dict(t='path',pts=loop,s=2.4,off=0,face=1,bank=1.4)],poke='boost',travels=True,place=(-.6,-2.1,1.45)): 
        with at((0,0,0),(0,0,0),1.08): fighter('#f2efe6','#e8432e','#ff9a4a')
    with node('rival',(0,0,0),move=[dict(t='path',pts=loop,s=2.4,off=4.3,face=1,bank=1.4)],poke='boost',travels=True,place=(1.6,1.0,2.6)): 
        with at((0,0,0),(0,0,0),1.08): fighter('#a9b2e6','#1fae94','#5affc0')
    for k in range(3):
        with node(f'bolt{k}',(0,0,0),move=[dict(t='path',pts=loop,s=2.4,off=1.35+k*.8,face=1)],poke='boost',travels=True,place=(.6+.5*k,-2.2,1.45)): cap((-.2,.12,.05),(.2,.12,.05),.035,'#ff4a3a',glow=7,n=6); cap((-.2,-.12,.05),(.2,-.12,.05),.035,'#ff4a3a',glow=7,n=6)
    for (x,c) in((-3.3,'#ff9a4a'),(-1.55,'#5affc0')):
        with at((x,-1.45,.03)):
            box((.62,.5,.95),(0,0,.48),'#2a2f66',bev=.04)
            for k in range(4): box((.5,.02,.13),(0,-.255,.2+k*.19),'#171b45',bev=.01); ball(.026,(.17,-.27,.2+k*.19),c,n=6,glow=5); ball(.026,(.09,-.27,.2+k*.19),'#ffd23f',n=6,glow=4)
    tube([(-3.0,-1.45,.5),(-2.75,-1.6,.28),(-2.4,-1.6,.24),(-2.05,-1.55,.3),(-1.86,-1.45,.5)],.03,'#6a72c0',n=6)
    for k in range(3):
        with node(f'packet{k}',(0,0,0),move=[dict(t='path',pts=[[-3.0,-1.45,.5],[-2.75,-1.6,.28],[-2.4,-1.6,.24],[-2.05,-1.55,.3],[-1.86,-1.45,.5]],s=.9,off=k*.45,face=0)],travels=True,place=(-2.4,-1.6,.24)): box((.12,.12,.12),(0,0,0),['#ffd23f','#5affc0','#ff9a4a'][k],bev=.02,glow=3)
    lamp('AREA',(-.5,-2.4,3.5),210,'#dfe4ff',4,target=(0,.5,.8)); lamp('POINT',(1.4,-.6,1.5),14,'#ff9a5a',.6); lamp('POINT',(-2.4,-1.9,1.0),5,'#ffd23f',.2)
