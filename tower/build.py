"""Turns a diorama into the files the website loads.

  python tower/build.py lidarcaster             full quality, a few minutes
  python tower/build.py lidarcaster --look      quick picture only, saved to tower/looks/
  python tower/build.py --all                   every diorama
"""
import sys,time,json,os,math,zlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE]
import numpy as np,cv2,bpy,bmesh
import kit,preview
from mathutils import Vector
OUT=os.path.join(HERE,'..','public','tower')
SMALL={'wear':768,'lift':512,'base':1024}
D=np.array([(math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)) for a in np.radians(range(5,56,10)) for e in np.radians((-22,-8,6,20,36))])

def join(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    return bpy.context.view_layer.objects.active
def split(o,keep):
    c=o.copy(); c.data=o.data.copy(); bpy.context.scene.collection.objects.link(c)
    bm=bmesh.new(); bm.from_mesh(c.data); bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if not keep[f.index]],context='FACES'); bm.to_mesh(c.data); bm.free(); return c
def fill(rgb,a,it=14):
    r=rgb.copy(); m=a.astype(np.float32); r[~a]=0
    for _ in range(it):
        bl=cv2.blur(r*m[...,None],(3,3)); w=cv2.blur(m,(3,3)); new=(m==0)&(w>1e-6); r[new]=bl[new]/w[new][:,None]; m[new]=1
    r[m==0]=rgb[a].mean(0); return r
def write_light(f,im):
    cv2.imwrite(f+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,86]); n=max(512,im.shape[0]//2); cv2.imwrite(f+'-small.webp',cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
def pack(o,org,uv):
    me=o.data; me.calc_loop_triangles(); L=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('loops',L)
    vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)-np.array(org,np.float32)
    c=np.empty(len(me.loops)*4,np.float32); me.color_attributes['Col'].data.foreach_get('color',c); c=c.reshape(-1,4)[:,:3]; c=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
    u=np.zeros((len(me.loops),2),np.float32)
    if uv: q=np.empty(len(me.loops)*2,np.float32); me.uv_layers['L'].data.foreach_get('uv',q); u=q.reshape(-1,2)
    r=np.zeros(len(L),dtype=[('p','<i2',3),('_','<i2'),('u','<u2',2),('c','u1',4)])
    r['p']=np.round(co[vi[L]]*3000).astype(np.int16); r['u']=np.round(np.clip(u[L],0,1)*65535); r['c'][:,:3]=np.round(np.clip(c[L],0,1)*255); r['c'][:,3]=255
    w=r.view('<u8').reshape(-1,2); od=np.lexsort((w[:,1],w[:,0])); sw=w[od]; new=np.ones(len(sw),bool); new[1:]=(sw[1:]!=sw[:-1]).any(1); inv=np.empty(len(sw),np.int64); inv[od]=np.cumsum(new)-1; un=sw[new]; return un.tobytes(),inv.astype('<u4' if len(un)>65535 else '<u2'),len(un)

def bake(f,B,G,size,spp):
    img=bpy.data.images.new('bake',size,size,float_buffer=True,alpha=True)
    for m in bpy.data.materials: n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=img; m.node_tree.nodes.active=n
    kit.cycles(spp); s=bpy.context.scene; s.cycles.use_denoising=False; s.cycles.max_bounces=4
    def go(lst,hide,clear):
        for o in hide: o.hide_render=True
        bpy.ops.object.select_all(action='DESELECT')
        for o in lst: o.select_set(True)
        bpy.context.view_layer.objects.active=lst[0]; bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=0,use_clear=clear)
        for o in hide: o.hide_render=False
    mv=[b for b in B if not b[2]['shadow']]; mo=[b[1] for b in mv]+[g[1] for g in G if not g[3]['shadow']]
    go([b[1] for b in B if b[2]['shadow']],mo,True)
    if mv: go([b[1] for b in mv],[],False)
    px=np.empty(size*size*4,np.float32); img.pixels.foreach_get(px); px=px.reshape(size,size,4); a=px[...,3]>.5; raw=np.nan_to_num(px[...,:3]).copy(); buried=cv2.morphologyEx(((raw.max(2)<2e-4)&a).astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); buried=cv2.dilate(buried,np.ones((3,3),np.uint8))>0; rgb=fill(raw,a&~buried,24)
    try:
        from pyoidn.denoise import denoise; rgb=np.asarray(denoise(np.ascontiguousarray(rgb),hdr=True)).copy()
    except ImportError: print('pyoidn is missing, using a plain blur. pip install -r tower/requirements.txt for clean lighting'); rgb=cv2.bilateralFilter(rgb,7,.25,3)
    hidden=cv2.dilate((rgb.max(2)<.004).astype(np.uint8),np.ones((3,3),np.uint8))>0; rgb=fill(rgb,a&~hidden&~buried,24)
    k=np.ones((3,3),np.uint8); rgb=cv2.medianBlur(cv2.erode(cv2.dilate(rgb.astype(np.float32),k),k),3)
    write_light(f,(np.sqrt(np.clip(rgb/8,0,1))[::-1,:,::-1]*255+.5).astype(np.uint8))

def build(name,size=2048,spp=26):
    t0=time.time(); size=SMALL.get(name,size); preview.make(name); B=[];G=[]
    parts=[('static',dict(objs=list(kit.STATIC),origin=Vector((0,0,0)),shadow=True,move=None,poke=None,place=(0,0,0),see=0))]+list(kit.NODES.items())
    for n,d in parts:
        lit=[o for o in d['objs'] if not o.data.materials[0]['glow']]; by={}
        for o in d['objs']:
            if o.data.materials[0]['glow']: by.setdefault(o.data.materials[0]['glow'],[]).append(o)
        if lit:
            o=join(lit)
            if n=='static':
                nn=np.zeros(len(o.data.polygons)*3); o.data.polygons.foreach_get('normal',nn); f=(nn.reshape(-1,3)@D.T).max(1)>-.02
                if f.all(): v=o
                elif f.any(): v=split(o,f); split(o,~f); bpy.data.objects.remove(o)
                else: v=o
            else: v=o; v.location=d['place']
            B.append((n,v,d))
        for g,l in by.items():
            o=join(l); G.append((n,o,g,d))
            if not d['shadow']: o.location=d['place']
    bpy.ops.object.select_all(action='DESELECT')
    for b in B:
        u=b[1].data.uv_layers
        while u: u.remove(u[0])
        u.active=u.new(name='L'); b[1].select_set(True)
    bpy.context.view_layer.objects.active=B[0][1]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=0); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin_method='FRACTION',margin=2.2/size,rotate=True,shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
    os.makedirs(OUT,exist_ok=True); f=os.path.join(OUT,name)
    bake(f,B,G,size,spp)
    blob=b'';man=[]
    for n,o,g,d in [(b[0],b[1],0,b[2]) for b in B]+G:
        v,i,c=pack(o,d['origin'],not g); e=dict(n=n,o=[round(x,4) for x in d['origin']],g=g,v=len(blob),vc=c); blob+=v; e['i']=len(blob); e['ic']=len(i); e['w']=i.itemsize; blob+=i.tobytes(); blob+=b'\0'*(-len(blob)%4)
        if d.get('parent'): e['p']=d['parent']
        for k in('move','poke','see'):
            if d[k]: e[k]=d[k]
        man.append(e)
    have={e['n'] for e in man}
    for n,d in kit.NODES.items():
        if n not in have: man.insert(0,{k:v for k,v in dict(n=n,o=[round(x,4) for x in d['origin']],vc=0,p=d.get('parent'),move=d['move'],poke=d['poke']).items() if v is not None})
    open(f+'.bin','wb').write(zlib.compress(blob,9)); json.dump(man,open(f+'.json','w'),separators=(',',':'))
    print(f'{name}: done in {time.time()-t0:.0f}s, {sum(os.path.getsize(f+x) for x in('.bin','.webp'))//1024} KB',flush=True)
if __name__=='__main__':
    a=sys.argv[1:]; names=[x for x in a if not x.startswith('-')]
    if '--all' in a: names=sorted(f[:-3] for f in os.listdir(os.path.join(HERE,'dioramas')) if f.endswith('.py') and f[0]!='_')
    if not names: print(__doc__)
    for n in names:
        if '--look' in a: os.makedirs(os.path.join(HERE,'looks'),exist_ok=True); preview.look(n,os.path.join(HERE,'looks',n+'.jpg'))
        else:
            build(n)
            if n not in('lift','base','wear','lobby','arcade','roof'): preview.still(n,os.path.join(OUT,n+'-still.webp'))
