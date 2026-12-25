from props import *
import colorsys
from mathutils.bvhtree import BVHTree

def build():
    world('#7a8ad0',.5,'#d8e0ff',1.5,az=-20,el=40)
    room('#262c5c','#2a3160',side='#20264f',name='LIDARCASTER',sign='#ff5a3c',slab='#b9bdd0')
    road='#343b60'
    box((8,1.7,.03),(0,-1.55,.03),road,bev=0); box((1.7,6,.032),(.9,0,.03),road,bev=0)
    for k in range(9): 
        if abs(-3.6+k*.95-.9)>.8: box((.45,.07,.012),(-3.65+k*.95,-1.55,.052),'#ffd23f',bev=0)
    for k in range(5): box((.07,.4,.012),(.9,-.2+k*.75,.055),'#ffd23f',bev=0)
    first=len(kit.STATIC); g=1.5
    office(-2.55,.75,1.35,1.0,1.75,'#c9785a','#8a93c4',5); office(-.85,1.0,1.15,1.1,2.75,'#8f9ad8','#6a74b8',8); office(-2.9,2.35,1.6,.9,1.5,'#7f8ac8','#6a74b8',4)
    solids=kit.STATIC[first:]
    ghosts=len(kit.STATIC); office(2.75,.9,1.1,1.1,2.5,'#ffffff','#ffffff',7); office(2.55,2.35,1.3,.9,1.9,'#ffffff','#ffffff',5); office(3.55,2.4,.6,.6,3.4,'#ffffff','#ffffff',9); office(2.75,-2.75,1.4,.5,.7,'#ffffff','#ffffff',2)
    marks=len(kit.STATIC)-ghosts
    for (x,y) in[(2.0,-.62),(1.95,.1),(2.6,-.35)]: person((x,y,.03),R.uniform(0,360),s=.62)
    G=kit.STATIC[ghosts:]; B0=marks
    V=[];F=[]
    for o in solids+G:
        b=len(V); V+=[tuple(v.co) for v in o.data.vertices]; F+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    people=sum(len(o.data.polygons) for o in solids+G[:B0]); bvh=BVHTree.FromPolygons(V,F)
    for o in G: bpy.data.objects.remove(o)
    del kit.STATIC[ghosts:]
    car=(-.55,-1.55); O=Vector((car[0]+.1,car[1],1.12))
    with node('humvee',(car[0],car[1],.05),move=[dict(t='bob',a=.018,s=9)],poke='jump'): 
        with at((car[0],car[1],.05),(0,0,0),.74): humvee()
        cyl(.05,.2,(O.x,O.y,O.z-.24),'#8b93b8',n=8)
        with joint('scanner',tuple(O),[dict(t='spin',ax='z',s=5)]):
            cyl(.15,.14,(O.x,O.y,O.z-.1),'#dfe6ff',n=18); cyl(.155,.06,tuple(O),'#ff5a3c',n=18,glow=3); box((.05,.05,.1),(O.x+.14,O.y,O.z),'#ffffff',bev=0,glow=4)
    groups={}; RNG=6.2
    def pt(p,c,s,key):
        bm=groups.setdefault(key,(bmesh.new(),[]))
        q=[bm[0].verts.new(p+Vector(d)*s) for d in((0,0,1),(.94,0,-.33),(-.47,.82,-.33),(-.47,-.82,-.33))]
        for t in((0,1,2),(0,2,3),(0,3,1),(1,3,2)): bm[0].faces.new([q[i] for i in t]); bm[1].append(c)
    beams=[]
    for i in range(300):
        az=2*math.pi*i/300
        for ch in range(40):
            el=math.radians(-24+ch*1.72); d=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))
            h,n,idx,dist=bvh.ray_cast(O,d,RNG); fl=None
            if d.z<0: 
                t=(.05-O.z)/d.z
                if t<RNG and (h is None or t<dist): h=O+d*t; dist=t; fl=True; idx=-1
            if h is None or not(-3.9<h.x<3.95 and -2.9<h.y<2.9 and h.z<2.95): continue
            if fl and (h-O).length<1.0: continue
            red=idx>=people; c='#%02x%02x%02x'%tuple(int(255*v) for v in colorsys.hsv_to_rgb(.7*min(1,dist/RNG)**.85,.85,1)) if not red else '#ff2a3c'
            pt(h,c,.02 if fl else (.034 if red else .027),('red',) if red else (int(3*i/300),))
            if not fl and i%25==0 and ch%6==2: beams.append((h,c))
    for k,(bm,C) in groups.items():
        for f in bm.faces: f.smooth=False
        nm='people' if k[0]=='red' else f'sweep{k[0]}'
        with node(nm,(0,0,0),move=[dict(t='glow',a=.5,s=2.2,ph=(k[0]*2.1 if k[0]!='red' else 0))],poke='flash'): add(bm,lambda co,p,C=C:C[p.index],5.0)
    with node('beams',tuple(O),move=[dict(t='glow',a=.7,s=6)],poke='flash'):
        for h,c in beams: cap(tuple(O),tuple(h),.007,c,glow=5,n=4)
    with at((-3.93,-.55,2.35),(0,0,90)):
        box((1.9,.07,1.35),(0,0,0),'#0d1024',bev=.04); 
        for (a,b,c,d) in[(-.8,.0,.8,.0),(.1,-.55,.1,.55),(-.5,.0,-.5,.55),(.5,-.55,.5,.0),(-.8,.35,.1,.35)]: cap((a,-.05,b),(c,-.05,d),.022,'#5a68b8',glow=1.5,n=5)
        poly([(-.1,-.09),(.1,-.09),(0,.14)],.02,(-.25,-.06,.0),'#ffd23f',(90,-90,0),glow=4)
        for (x,z) in[(.5,-.3),(-.5,.42),(.1,.4)]: ball(.045,(x,-.06,z),'#ff2a3c',(1,.4,1),n=8,glow=4)
    lamp('AREA',(-1.4,-1.8,3.5),150,'#cfd8ff',3); lamp('POINT',(O.x,O.y-.4,1.6),12,'#ff7a5c',.3); lamp('AREA',(2,-2,3.5),25,'#7a8cff',3)
