import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
import bpy,kit,importlib
def make(n,lift=True):
    kit.reset(); kit.R.seed(sum(map(ord,n))); m=importlib.import_module('dioramas.'+n); m.build()
    if lift and n not in('lift','base','wear'): kit.shaft(*((-.25,.9) if n=='roof' else ()))
def still(n,out):
    """picture with a see through background, for the list and for browsers without 3D"""
    import cv2
    make(n,False); s=bpy.context.scene; s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
    for v in kit.NODES.values():
        for o in v['objs']: o.location=v['place']
    big=n in('roof','base'); kit.camera(target=(-.3,0,2.1 if big else 1.72),dist=31 if big else 26.5,az=30,el=9); kit.cycles(24); s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.view_settings.view_transform='Standard'; s.render.resolution_x=1100; s.render.resolution_y=700; s.render.resolution_percentage=100; s.render.image_settings.file_format='PNG'; s.render.filepath='/tmp/still.png' if os.name!='nt' else os.path.join(os.environ['TEMP'],'still.png'); bpy.ops.render.render(write_still=True)
    im=cv2.imread(s.render.filepath,cv2.IMREAD_UNCHANGED); ys,xs=im[...,3].nonzero(); im=im[max(0,ys.min()-4):ys.max()+4,max(0,xs.min()-4):xs.max()+4]; cv2.imwrite(out,im,[cv2.IMWRITE_WEBP_QUALITY,86]); print('saved',out)
def look(n,out):
    make(n)
    for v in kit.NODES.values():
        for o in v['objs']: o.location=v['place']
    big=n in('roof','base'); kit.preview(os.path.abspath(out),w=900,h=660,spp=20,**(dict(dist=26,target=(-.4,0,2)) if big else dict(dist=9,target=(0,0,1.25)) if n=='lift' else {})); print('saved',out)
