"""Plays every motion on a floor and lists parts that pass through each other.

  python tower/clip.py prime-weaver      or --all
"""
import sys,os,math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE]
import bpy,kit,preview
import numpy as np
from mathutils import Vector,Matrix,Quaternion
from mathutils.bvhtree import BVHTree
from check import hexof
AX={'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}
def along(m,d):
    P=[Vector(p) for p in m['pts']]; loop=len(P)>8; P+=P[:1] if loop else []; L=[(b-a).length for a,b in zip(P,P[1:])]; T=sum(L); d=d%T if loop else max(0,min(d%(T+m.get('hold',0)*m['s']),T))
    for a,b,l in zip(P,P[1:],L):
        if d<=l+1e-6: return a.lerp(b,d/(l or 1))
        d-=l
    return P[-1]
def pose(d,t,origin,look=(0,0)):
    loc=Vector(origin); q=Quaternion()
    for m in d['move'] or []:
        w=t*m.get('s',1)+m.get('ph',0); k=m['t']; ax=Vector(AX.get(m.get('ax'),m.get('ax')) if isinstance(m.get('ax','z'),str) else m['ax']) if m.get('ax') else Vector((0,0,1))
        if k=='bob': loc.z+=math.sin(w)*m['a']
        elif k=='hop': loc.z+=abs(math.sin(w))*m['a']
        elif k=='swing' or k=='wave': q=q@Quaternion(ax,math.sin(w)*m['a'])
        elif k=='spin': q=q@Quaternion(ax,w)
        elif k=='path':
            v=m['s']*t+m.get('off',0); loc=along(m,v)
            if m.get('face'): a,b=along(m,v-.3),along(m,v+.3); q=q@Quaternion((0,0,1),math.atan2(b.y-a.y,b.x-a.x))
    if d['name'].endswith('.h'): q=q@Quaternion((0,0,1),look[0]*.38)@Quaternion((1,0,0),look[1]*.14)
    return Matrix.Translation(loc)@q.to_matrix().to_4x4()
def mesh(o,off):
    n=len(o.data.vertices); v=np.empty(n*3); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]-np.array(off); return v,[tuple(f.vertices) for f in o.data.polygons]
def clip(n,steps=16,extra=None):
    preview.make(n); extra and extra(); bpy.context.view_layer.update(); N=kit.NODES; S=[]; out={}
    for k,d in N.items(): d['name']=k; d.setdefault('parent',None)
    for o in kit.STATIC:
        if max(o.dimensions)<5.5 or o.dimensions.z>1: S.append((o,*mesh(o,(0,0,0))))
    still=[(o,BVHTree.FromPolygons(v.tolist(),f)) for o,v,f in S]
    P={k:[(o,*mesh(o,d['origin'])) for o in d['objs']] for k,d in N.items() if d['see']!=.5}
    def family(k): return N[k]['parent'] or k
    for i in range(steps):
        t=i*1.37; look=((-1,-1),(1,1),(-1,1),(1,-1),(0,0))[i%5]; W={}
        def world(k):
            if k not in W:
                d=N[k]; p=d['parent']; W[k]=(world(p) if p else Matrix())@pose(d,t,Vector(d['origin'])-(Vector(N[p]['origin']) if p else Vector()),look)
            return W[k]
        T={}
        for k in P:
            M=np.array(world(k)); T[k]=[(o,BVHTree.FromPolygons((v@M[:3,:3].T+M[:3,3]).tolist(),f)) for o,v,f in P[k]]
        K=list(T)
        for x,a in enumerate(K):
            for b in ['static']+K[x+1:]:
                kin=b!='static' and (N[a]['parent']==b or N[b]['parent']==a)
                for o,A in T[a]:
                    for q,B in (still if b=='static' else T[b]):
                        h=A.overlap(B)
                        if not h: continue
                        key=(a,hexof(o),b,hexof(q)); e=out.setdefault(key,[0,0,o,q,kin]); e[0]+=1; e[1]=max(e[1],len(h))
    print(f'== {n}')
    for (a,ca,b,cb),(times,size,o,q,kin) in sorted(out.items(),key=lambda r:(r[1][4],-r[1][0],-r[1][1])): print(f"   {'joint ' if kin else '      '}{times:2d}/{steps} {size:4d}  {a} {ca} x {b} {cb}")
if __name__=='__main__':
    for n in [x for x in sys.argv[1:] if x[0]!='-'] or sorted(f[:-3] for f in os.listdir(os.path.join(HERE,'dioramas')) if f.endswith('.py') and f[0]!='_' and f[:-3]!='wear'): clip(n)
