import bpy,bmesh,math,random,sys,os
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
from mathutils import Vector,Matrix,Euler
R=random.Random(7)
FONT=None
H=3.7
def lin(h):
    if isinstance(h,(tuple,list)): return tuple(h)[:3]
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def reset():
    global FONT
    bpy.ops.wm.read_factory_settings(use_empty=True)
    FONT=bpy.data.fonts.load(os.path.join(HERE,'Bungee.ttf'))
    NTH[0]=0;STATIC.clear();NODES.clear();MATS.clear()
STATIC=[];NODES={};MATS={}
CUR=[None];NTH=[0]
class node:
    """group that moves on the page. move/poke are plain data the page understands, see README.
    a node made inside another node follows it, so an arm can swing on a body that jumps"""
    def __init__(s,name,origin=(0,0,0),move=None,poke=None,travels=False,place=(0,0,0),see=0): s.n=name;s.d=dict(objs=[],origin=Vector(origin),shadow=not travels,move=move,poke=poke,place=place,see=see,parent=None)
    def __enter__(s):
        s.p=CUR[0]
        if s.p:
            q=NODES[s.p]; s.d['parent']=s.p; s.d['shadow']=q['shadow']; s.d['place']=q['place']
        NODES.setdefault(s.n,s.d); CUR[0]=s.n
    def __exit__(s,*a): CUR[0]=s.p
def joint(name,at_,move=None,poke=None,**k):
    """node whose pivot and axes are in the local space of the current at()"""
    M=GM[-1]; ax=M.to_3x3().normalized(); mv=[]
    for m in move or []:
        m=dict(m)
        if m.get('ax') in('x','y','z'): m['ax']=[round(v,3) for v in ax@Vector({'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[m['ax']])]
        mv.append(m)
    return node(name,tuple(M@Vector(at_)),move=mv or None,poke=poke,**k)
def mat(kind,strength=0):
    k=(kind,strength)
    if k in MATS: return MATS[k]
    m=bpy.data.materials.new(f'{kind}_{strength}'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    o=nt.nodes.new('ShaderNodeOutputMaterial'); a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name='Col'
    if kind=='d':
        b=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(a.outputs['Color'],b.inputs['Color'])
    else:
        b=nt.nodes.new('ShaderNodeEmission'); nt.links.new(a.outputs['Color'],b.inputs['Color']); b.inputs['Strength'].default_value=strength
    nt.links.new(b.outputs[0],o.inputs[0]); MATS[k]=m; m['glow']=strength; return m
def add(bm,color,glow=0,smooth=False,M=None,angle=35):
    if M is not None: bm.transform(M)
    me=bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free()
    c=lin(color) if not callable(color) else None
    at=me.color_attributes.new('Col','FLOAT_COLOR','CORNER')
    for p in me.polygons:
        for li in p.loop_indices:
            cc=c or lin(color(me.vertices[me.loops[li].vertex_index].co,p)); at.data[li].color=(*cc,1)
    if smooth:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(angle))
    me.materials.append(mat('e',glow) if glow else mat('d'))
    ob=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(ob)
    if CUR[0]: NODES[CUR[0]]['objs'].append(ob)
    else: STATIC.append(ob)
    return ob
def T(loc=(0,0,0),rot=(0,0,0),scale=(1,1,1)):
    if not isinstance(scale,(tuple,list)): scale=(scale,)*3
    return Matrix.LocRotScale(Vector(loc),Euler([math.radians(a) for a in rot]),Vector(scale))
GM=[Matrix()]
class at:
    def __init__(s,loc=(0,0,0),rot=(0,0,0),scale=1): s.m=T(loc,rot,scale)
    def __enter__(s): GM.append(GM[-1]@s.m)
    def __exit__(s,*a): GM.pop()
def box(size,loc,color,rot=(0,0,0),bev=.03,glow=0,seg=1):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bm.transform(Matrix.Diagonal((*size,1)))
    b=min(bev,min(size)*.45)
    if b>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,affect='EDGES',profile=.5)
    return add(bm,color,glow,seg>1,GM[-1]@T(loc,rot))
def cyl(r,h,loc,color,rot=(0,0,0),n=20,r2=None,glow=0,bev=0,smooth=True):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
    if bev: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-5],offset=bev,segments=1,affect='EDGES')
    return add(bm,color,glow,smooth,GM[-1]@T(loc,rot))
def ball(r,loc,color,scale=(1,1,1),rot=(0,0,0),n=16,glow=0,lump=0,smooth=True):
    bm=bmesh.new()
    if lump:
        bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r)
        for v in bm.verts: v.co*=1+R.uniform(-lump,lump)
    else: bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(6,n*5//8),radius=r)
    return add(bm,color,glow,smooth and not lump,GM[-1]@T(loc,rot,scale),80)
def soft(size,loc,color,p=3,rot=(0,0,0),n=22,taper=None,glow=0,shape=None):
    """rounded box, the shape most things here are made of. p=2 is an egg, p=5 is nearly a box. taper=(bottom,top) widths"""
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=max(8,n*2//3),radius=1)
    for v in bm.verts:
        c=v.co; k=(abs(c.x)**p+abs(c.y)**p+abs(c.z)**p)**(-1/p); c*=k
        if taper: t=(c.z+1)/2; w=taper[0]+(taper[1]-taper[0])*t; c.x*=w; c.y*=w
        c.x*=size[0]/2; c.y*=size[1]/2; c.z*=size[2]/2
        if shape: v.co=shape(c)
    return add(bm,color,glow,True,GM[-1]@T(loc,rot),70)
def lathe(prof,loc,color,rot=(0,0,0),n=22,glow=0,angle=40):
    """spins (radius,height) points around z"""
    bm=bmesh.new(); rings=[[bm.verts.new((r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z)) for k in range(n)] if r>1e-4 else [bm.verts.new((0,0,z))] for r,z in prof]
    for a,b in zip(rings[:-1],rings[1:]):
        for k in range(n):
            q=(k+1)%n
            if len(a)==1 and len(b)==1: continue
            bm.faces.new((a[0],b[q],b[k]) if len(a)==1 else (a[k],a[q],b[0]) if len(b)==1 else (a[k],a[q],b[q],b[k]))
    for r,f in((rings[0],-1),(rings[-1],1)):
        if len(r)>1: bm.faces.new(r[::f])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return add(bm,color,glow,True,GM[-1]@T(loc,rot),angle)
def curve(pts,k=5):
    """smooth line through the points"""
    P=[Vector(p) for p in pts]; Q=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]
        for j in range(k): t=j/k; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return Q+[P[-1]]
def lock(pts,r,color,n=8,tip=.06):
    """a chunky strand of hair (or a leaf, or a fin) that swells and then ends in a point"""
    return tube(curve(pts),r,color,n=n,taper=lambda t:max(tip,min(1,(.55+1.6*t) if t<.28 else 1)*(1-max(0,(t-.45)/.55)**1.9)))
def cap(a,b,r1,color,r2=None,n=12,glow=0):
    a=Vector(a);b=Vector(b);NTH[0]+=1;k=1+.004*(NTH[0]%4);r2=k*(r1 if r2 is None else r2);r1*=k;d=b-a
    L=d.length
    bm=bmesh.new(); rings=[]
    prof=[]
    for i in range(1,5): t=math.pi/2*(i/4); prof.append((-r1*math.cos(t),r1*math.sin(t)))
    for i in range(0,4): t=math.pi/2*(i/4); prof.append((L+r2*math.sin(t),r2*math.cos(t)))
    s=bm.verts.new((0,0,-r1)); e=bm.verts.new((0,0,L+r2))
    for z,r in prof: rings.append([bm.verts.new((r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z)) for k in range(n)])
    for k in range(n):
        q=(k+1)%n; bm.faces.new((s,rings[0][q],rings[0][k])); bm.faces.new((e,rings[-1][k],rings[-1][q]))
        for i in range(len(rings)-1): bm.faces.new((rings[i][k],rings[i][q],rings[i+1][q],rings[i+1][k]))
    q=d.to_track_quat('Z','Y') if L>1e-6 else Euler().to_quaternion()
    return add(bm,color,glow,True,GM[-1]@Matrix.Translation(a)@q.to_matrix().to_4x4(),80)
def tube(pts,r,color,n=8,glow=0,closed=False,taper=None):
    pts=[Vector(p) for p in pts]; bm=bmesh.new(); rings=[]; N=len(pts); last=None; F=[]
    for i in range(N):
        t=(pts[(i+1)%N if closed else min(i+1,N-1)]-pts[(i-1)%N if closed else max(i-1,0)]).normalized()
        s=t.cross(Vector((0,0,1))) if last is None else last-t*last.dot(t); s=s.normalized() if s.length>.05 else t.cross(Vector((0,1,0))).normalized(); last=s; F.append((s,t))
    turn=0
    if closed: s0,t0=F[0]; e=last-t0*last.dot(t0); turn=math.atan2(e.dot(s0.cross(t0)),e.dot(s0))
    for i,p in enumerate(pts):
        s,t=F[i]; u=s.cross(t); c,q=math.cos(-turn*i/N),math.sin(-turn*i/N); s,u=s*c+u*q,u*c-s*q
        rr=r*(taper(i/(N-1)) if taper else 1)
        rings.append([bm.verts.new(p+(s*math.cos(2*math.pi*k/n)+u*math.sin(2*math.pi*k/n))*rr) for k in range(n)])
    for i in range(N if closed else N-1):
        a=rings[i];b=rings[(i+1)%N]
        for k in range(n): bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k]))
    if not closed: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    return add(bm,color,glow,True,GM[-1],60)
def flat(w,d,loc,color):
    """one square lying on the floor, for tiles and markings"""
    bm=bmesh.new(); bm.faces.new([bm.verts.new((x*w/2,y*d/2,0)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))])
    return add(bm,color,0,False,GM[-1]@T(loc,(0,0,0)))
def poly(pts,h,loc,color,rot=(0,0,0),bev=0,glow=0):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in pts])
    r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,h),verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=1,affect='EDGES')
    return add(bm,color,glow,False,GM[-1]@T(loc,rot))
def ribbon(path,w,color,z=0,closed=True,off=0,th=.03,glow=0):
    P=[Vector(p) for p in path];N=len(P);bm=bmesh.new();row=[]
    for i in range(N):
        t=(P[(i+1)%N]-P[i-1]).normalized(); s=Vector((-t.y,t.x,0)).normalized()
        c=P[i]+s*off; row.append([bm.verts.new(c+s*w/2+Vector((0,0,z))),bm.verts.new(c-s*w/2+Vector((0,0,z)))])
    for i in range(N if closed else N-1):
        a=row[i];b=row[(i+1)%N]; f=bm.faces.new((a[1],b[1],b[0],a[0])); f.material_index=0
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bm.faces: 
        bm.faces.ensure_lookup_table()
        if bm.faces[0].normal.z<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    return add(bm,color,glow,False,GM[-1])
def text(s,size,loc,color,rot=(90,0,0),ext=.03,glow=0,align='LEFT',bev=0,space=1):
    cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.font=FONT; cu.size=size; cu.extrude=ext; cu.align_x=align; cu.resolution_u=3; cu.bevel_depth=bev; cu.space_character=space
    ob=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(ob)
    me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(ob)
    bm=bmesh.new(); bm.from_mesh(me); return add(bm,color,glow,False,GM[-1]@T(loc,rot))
def lamp(kind,loc,energy,color,size=1,rot=None,target=None,sy=None):
    l=bpy.data.lights.new('l',kind); l.energy=energy; l.color=lin(color)
    if kind=='AREA': l.size=size; 
    elif kind!='SUN': l.shadow_soft_size=size
    if kind=='AREA' and sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=GM[-1]@Vector(loc)
    if target is not None: o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    elif rot: o.rotation_euler=[math.radians(a) for a in rot]
    return o
def room(wall,floor,side=None,slab='#e9e2d6',ceil=None,name=None,sign='#1d1b2e',basement=False):
    side=side or wall
    box((8.4,6.4,.25),(-.05,.05,-.125),slab,bev=.02); flat(8.1,6.0,(0,0,.003),floor)
    box((8.4,6.4,.25),(-.05,.05,H+.125),slab,bev=.02)
    box((8.2,.2,H),(-.1,3.1,H/2),slab,bev=0)
    dz,d0,d1=2.3,-2.95,-1.75
    for a,b,z0,z1 in((-3.1,d0,0,H),(d1,3.1,0,H),(d0,d1,dz,H)): box((.2,b-a,z1-z0),(-4.1,(a+b)/2,(z0+z1)/2),slab,bev=0)
    for a,b,z0,z1 in((-3.012,d0,0,H),(d1,3.0,0,H),(d0,d1,dz,H)): box((.04,b-a,z1-z0),(-3.99,(a+b)/2,(z0+z1)/2),side,bev=0)
    for y in(d0+.03,d1-.03): box((.3,.07,dz),(-4.09,y,dz/2-.02),'#ffc53a',bev=.012)
    box((.32,d1-d0+.05,.09),(-4.09,(d0+d1)/2,dz-.025),'#ffc53a',bev=.012); box((.5,d1-d0-.09,.03),(-4.2,(d0+d1)/2,.012),'#8a8490',bev=0)
    box((8.012,.04,H),(.006,2.99,H/2),wall,bev=0)
    if ceil: box((8.0,6.0,.03),(0,0,H-.01),ceil,bev=0)
    cyl(.09,H,(3.9,2.75,H/2),slab,n=12); 
    if name: text(name,.42,(-4.12,-3.155,-.205),sign,ext=.012)
def shaft(z0=-.25,z1=3.95,c='#c9543a'):
    for x,y in((-5.65,-3.0),(-5.65,-1.7),(-4.35,-1.7)): box((.08,.08,z1-z0),(x,y,(z0+z1)/2),c,bev=0)
    for z in (z0+.05,(z0+z1)/2):
        box((1.3,.05,.06),(-5,-1.7,z),c,bev=0); box((.05,1.3,.06),(-5.65,-2.35,z),c,bev=0)
    for k in range(2):
        a=z0+.05+k*2.1; tube([(-5.65,-1.7,a),(-4.35,-1.7,min(z1,a+2.1))],.02,c,n=4)
def world(sky='#9fc4e8',strength=.5,sun='#ffdcae',sune=3.2,az=-28,el=36):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True
    bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    out=[n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD']; out=out[0] if out else w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],out.inputs[0])
    bg.inputs[0].default_value=(*lin(sky),1); bg.inputs[1].default_value=strength
    a=math.radians(az);e=math.radians(el); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
    l=bpy.data.lights.new('sun','SUN'); l.energy=sune; l.color=lin(sun); l.angle=math.radians(2.5)
    o=bpy.data.objects.new('sun',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
def cycles(spp):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.device='CPU'; s.cycles.use_adaptive_sampling=True; s.cycles.max_bounces=5; s.cycles.diffuse_bounces=4; s.cycles.sample_clamp_indirect=6
    s.view_settings.view_transform='AgX'; s.render.threads_mode='AUTO'
def camera(target=(-.3,0,1.75),dist=21,az=30,el=9,fov=24):
    c=bpy.data.cameras.new('c'); c.angle=math.radians(fov); o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o)
    a=math.radians(az);e=math.radians(el); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
    o.location=Vector(target)+d*dist; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def preview(path,w=760,h=620,spp=32,**k):
    camera(**k); cycles(spp); s=bpy.context.scene; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.filepath=path; s.render.image_settings.file_format='JPEG'
    bpy.ops.render.render(write_still=True)

