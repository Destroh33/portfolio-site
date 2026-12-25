"""Looks for things that would show up as glitches: inside out surfaces, holes, faces that flicker, loose bits, parts poking out of the room.

  python tower/check.py lidarcaster      or --all
"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE]
import bpy,bmesh,math,numpy as np,kit,preview
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def hexof(o):
    c=o.data.color_attributes['Col'].data[0].color; return '#'+''.join('%02x'%int(255*min(1,(x*12.92 if x<=.0031308 else 1.055*x**(1/2.4)-.055))+.5) for x in c[:3])
def check(n):
    preview.make(n); L=[('static',o,None) for o in kit.STATIC]
    for k,d in kit.NODES.items():
        for o in d['objs']: o.location=d['place']; L.append((k,o,d))
    bpy.context.view_layer.update(); out=[]
    V=[];F=[];own=[]; door={o for o in kit.STATIC if hexof(o) in('#ffc53a','#8a8490') and o.matrix_world.translation.x<-3.9 or max(o.dimensions)>5.5 or abs(o.matrix_world.translation.x+4.2)<.01}
    for i,(k,o,d) in enumerate(L):
        bm=bmesh.new(); bm.from_mesh(o.data); M=o.matrix_world; c=sum((M@Vector(b) for b in o.bound_box),Vector())/8; tag=f'{k} {hexof(o)} at {c.x:.2f},{c.y:.2f},{c.z:.2f} ({len(bm.faces)} faces)'
        edge=[e for e in bm.edges if len(e.link_faces)!=2]
        if not edge and len(bm.faces)>3 and bm.calc_volume(signed=True)<-1e-7: out.append('INSIDE OUT  '+tag)
        elif edge and k!='static' and not d['see'] and len(bm.faces)>1: out.append(f'HOLES       {tag} open edges {len(edge)}')
        b=len(V); V+=[tuple(M@v.co) for v in bm.verts]; bm.verts.index_update()
        for f in bm.faces: F.append(tuple(b+v.index for v in f.verts)); own.append(i)
        bb=[M@Vector(x) for x in o.bound_box]
        if n not in('lift','base','roof') and (not d or not any(m['t']=='path' for m in d['move'] or [])):
            lo=[min(x[a] for x in bb) for a in range(3)]; hi=[max(x[a] for x in bb) for a in range(3)]
            if o not in door and hexof(o)!='#ffc53a' and lo[0]<-3.25 and hi[0]>-4 and lo[1]<-1.8 and hi[1]>-2.9 and lo[2]<2.1 and hi[2]>.13: out.append('IN THE DOOR '+tag)
            if hexof(o)!='#c9543a' and (lo[0]<-4.3 and hi[0]>-4.2 and o not in door) or hi[0]>4.2 or (hi[1]>3.05 and lo[1]>-3 and lo[1]<2.99 and hi[2]-lo[2]<3.6) or lo[1]<-3.2 or (hi[2]>3.72 and lo[2]<3.6): out.append('POKES OUT   '+tag)
        bm.free()
    T=BVHTree.FromPolygons(V,F); cam=[Vector((math.sin(math.radians(a))*math.cos(math.radians(e)),-math.cos(math.radians(a))*math.cos(math.radians(e)),math.sin(math.radians(e)))) for a in(18,30,42) for e in(5,14)]
    bad={}
    for q,f in enumerate(F):
        P=[Vector(V[i]) for i in f]; c=sum(P,Vector())/len(P); nr=Vector()
        for i in range(len(P)): nr+=P[i].cross(P[(i+1)%len(P)])
        ar=nr.length/2
        if ar<4e-4: continue
        nr.normalize()
        for t in(0,.45,.8):
            for i in range(0,len(P),max(1,len(P)//4)):
                p=c.lerp(P[i],t)
                for h,hn,j,dist in T.find_nearest_range(p,3e-4):
                    if j!=q and own[j]!=own[q] and abs(hn.dot(nr))>.9995 and hn.dot(nr)>0 and any(nr.dot(v)>.02 and T.ray_cast(p+nr*.004,v,30)[0] is None for v in cam):
                        a,b=sorted((own[q],own[j])); bad.setdefault((a,b),[0,p])[0]+=1
                if t==0: break
    for (a,b),(k,p) in sorted(bad.items(),key=lambda x:-x[1][0])[:14]:
        if True: out.append(f'FLICKER     {L[a][0]} {hexof(L[a][1])} and {L[b][0]} {hexof(L[b][1])} at {p.x:.2f},{p.y:.2f},{p.z:.2f} x{k}')
    print(f'== {n}: {len(L)} pieces, {len(F)} faces, {len(out)} to look at',flush=True); [print('   '+x,flush=True) for x in out]
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[0]!='-'] or sorted(f[:-3] for f in os.listdir(os.path.join(HERE,'dioramas')) if f.endswith('.py') and f[0]!='_')
    for n in a: check(n)
