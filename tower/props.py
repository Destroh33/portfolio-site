import os
from kit import *
from people import *
import kit
def oval(rx,ry,n=72,cx=0,cy=0,p=2.6):
    P=[]
    for i in range(n):
        a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a)
        P.append((cx+rx*math.copysign(abs(c)**(2/p),c),cy+ry*math.copysign(abs(s)**(2/p),s),0))
    return P
def bike(body='#ffd21f',dark='#15161f',trim='#2f6bff',rider='#e9ecf5',helmet='#ffd21f',glow=0):
    k=dict(glow=glow)
    for x in (-.52,.52):
        tw=[(x+.27*math.cos(a),0,.31+.27*math.sin(a)) for a in [2*math.pi*i/22 for i in range(22)]]
        tube(tw,.075,dark,n=8,closed=True,**k); cyl(.17,.05,(x,0,.31),trim,(90,0,0),n=14,**k)
    prof=[(-.62,.62),(-.95,.86),(-.86,.92),(-.35,.72),(-.05,.74),(.12,.9),(.42,.88),(.68,.66),(.74,.5),(.48,.52),(.3,.26),(-.2,.24),(-.3,.45)]
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,-.13,z)) for x,z in prof]); r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,.26,0),verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_length()>.05],offset=.03,segments=1,affect='EDGES')
    add(bm,body,glow,False,GM[-1])
    box((.5,.28,.09),(-.02,0,.5),dark,(0,-8,0),bev=.02,**k); box((.42,.29,.05),(.1,0,.7),trim,(0,-20,0),bev=.02,**k)
    box((.16,.2,.22),(.52,0,.9),'#8fd3ff',(0,-38,0),bev=.03,**k); cap((.3,-.2,.92),(.34,.2,.92),.025,dark,**k); cap((.52,-.1,.31),(.36,-.1,.86),.03,dark,**k); cap((.52,.1,.31),(.36,.1,.86),.03,dark,**k)
    cap((-.52,-.12,.3),(-.05,-.12,.36),.035,dark,**k); cyl(.05,.45,(-.5,-.16,.5),'#c9ccd6',(0,75,0),n=10,**k)
    soft((.6,.36,.32),(-.15,0,1.06),rider,rot=(0,-30,0),p=2.6,**k); soft((.44,.42,.42),(.24,0,1.4),helmet,p=2.6,**k); soft((.2,.38,.17),(.38,0,1.4),dark,p=2.6,n=18,**k); soft((.435,.08,.435),(.235,0,1.402),trim,p=2.6,n=18,**k)
    for y in(-1,1):
        cap((.04,y*.17,1.16),(.16,y*.27,.98),.07,rider,**k); cap((.16,y*.27,.98),(.31,y*.2,.93),.062,rider,**k); ball(.07,(.34,y*.2,.92),dark,n=12,**k)
        cap((-.34,y*.1,.88),(.02,y*.2,.68),.095,dark,.085,**k); cap((.02,y*.2,.68),(-.2,y*.17,.42),.08,dark,**k); soft((.24,.12,.11),(-.15,y*.17,.36),rider,p=2.6,n=14,**k)
def mocapcam(loc,yaw):
    with at(loc,(0,28,yaw)):
        box((.3,.26,.26),(0,0,0),'#20243a',bev=.04); cyl(.1,.1,(.18,0,0),'#11131f',(0,90,0),n=14); tube([(.2,.115*math.cos(a),.115*math.sin(a)) for a in [2*math.pi*i/16 for i in range(16)]],.018,'#3fd0ff',n=6,closed=True,glow=6)
def tower(x,y,w,d,h,c,win='#ffd98a',lit=.35,broken=True,glow=2.2,rot=0,gap=.3):
    with at((x,y,0),(0,0,rot)):
        box((w,d,h),(0,0,h/2),c,bev=.02)
        nx=max(2,int(w/.2)); nz=int(h/gap)
        for i in range(nx):
            for k in range(1,nz):
                if R.random()<.12: continue
                l=R.random()<lit; box((w/nx*.55,.03,gap*.5),(-w/2+w/nx*(i+.5),-d/2-.005,k*gap+.05),win if l else '#2a1a1c',bev=0,glow=glow if l else 0)
        ny=max(2,int(d/.22))
        for i in range(ny):
            for k in range(1,nz):
                if R.random()<.2: continue
                l=R.random()<lit; box((.03,d/ny*.55,gap*.5),(w/2+.005,-d/2+d/ny*(i+.5),k*gap+.05),win if l else '#2a1a1c',bev=0,glow=glow if l else 0)
        if broken:
            for q in range(7): box((R.uniform(.12,.3),R.uniform(.12,.3),R.uniform(.12,.42)),(R.uniform(-w/2,w/2)*.85,R.uniform(-d/2,d/2)*.8,h+.05),c,(R.uniform(-25,25),R.uniform(-25,25),R.uniform(0,90)),bev=0)
            for q in range(4): 
                x0=R.uniform(-w/2,w/2)*.8; cap((x0,0,h),(x0+R.uniform(-.2,.2),R.uniform(-.2,.2),h+R.uniform(.25,.55)),.012,'#1d1214',n=5)
def rock(w,d,h,loc,c,rot=0,n=11):
    pts=[]
    for i in range(n):
        a=2*math.pi*i/n; k=R.uniform(.82,1.08); pts.append((w/2*k*math.cos(a),d/2*k*math.sin(a)))
    bm=bmesh.new(); top=[bm.verts.new((x,y,h)) for x,y in pts]; mid=[bm.verts.new((x*R.uniform(.72,.95),y*R.uniform(.72,.95),h*.45)) for x,y in pts]; bot=[bm.verts.new((x*.5,y*.5,0)) for x,y in pts]
    bm.faces.new(top); bm.faces.new(bot[::-1])
    for i in range(n):
        j=(i+1)%n; bm.faces.new((mid[i],mid[j],top[j],top[i])); bm.faces.new((bot[i],bot[j],mid[j],mid[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    tc,sc=c; add(bm,lambda co,p: tc if p.normal.z>.8 else sc,0,False,GM[-1]@T(loc,(0,0,rot)))
def roofcurve(w,d,z,c,lift=.22,edge='#ffb03a',th=.07):
    bm=bmesh.new(); n=10; V={}
    for i in range(n+1):
        for j in range(n+1):
            u=i/n*2-1; v=j/n*2-1; m=max(abs(u),abs(v)); hh=(1-m)**1.5*.62+lift*(abs(u*v)**2.2)
            V[i,j]=bm.verts.new((u*w/2,v*d/2,hh))
    for i in range(n):
        for j in range(n): bm.faces.new((V[i,j],V[i+1,j],V[i+1,j+1],V[i,j+1]))
    r=bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=th); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    add(bm,c,0,True,GM[-1]@T((0,0,z)),30)
def tree(pts,r,c='#0d0b10'):
    tube(pts,r,c,n=7,taper=lambda t:1-.85*t)
def cloud(x,y,z,s,c='#ffffff'):
    for (dx,dz,r) in[(-.5,0,.26),(-.2,.13,.34),(.16,.17,.36),(.5,.02,.27),(0,-.06,.34)]: ball(r*s,(x+dx*s,y,z+dz*s),c,(1,.55,.9),n=16)
def axolotl():
    p='#ff9ccb'; b='#ffc9e2'; g='#e8448f'
    ball(.4,(0,.02,.62),p,(1,.88,1.12),n=22); ball(.31,(0,-.12,.58),b,(.95,.82,1.05),n=20)
    ball(.5,(0,-.03,1.33),p,(1.15,.94,.86),n=26)
    for s in(-1,1):
        ball(.075,(s*.23,-.46,1.38),'#1d1220',(1,.6,1.15),n=12); ball(.026,(s*.23-.025,-.505,1.42),'#ffffff',n=6,glow=1.5); ball(.075,(s*.36,-.39,1.24),'#ff6fae',(1,.5,.65),n=10)
        for k,(dz,ang,l) in enumerate([(.24,48,.46),(.04,14,.5),(-.14,-20,.42)]):
            a=math.radians(ang); x0,z0=s*.5,1.36+dz; ex,ez=x0+s*l*math.cos(a),z0+l*math.sin(a)
            tube([(x0-s*.08,.03,z0),((x0+ex)/2,.05,(z0+ez)/2+.03),(ex,.05,ez)],.06,g,n=8,taper=lambda t:1-.35*t); ball(.06,(ex,.05,ez),g,n=10)
            for q in range(5):
                t=.25+q*.17; cx,cz=x0+(ex-x0)*t,z0+(ez-z0)*t
                for d in(-1,1): cap((cx,.05,cz),(cx-d*math.sin(a)*.12*s+s*.05,.03,cz+d*math.cos(a)*.12+.02),.026,'#ff5fa2',.014,n=6)
        ball(.15,(s*.2,-.1,.17),p,(1,1.35,.85),n=14)
    tube([(-.1+.2*i/8,-.485-.012*math.sin(math.pi*i/8),1.235-.035*math.sin(math.pi*i/8)) for i in range(9)],.014,'#1d1220',n=5)
    tube([(0,.3,.42),(0,.6,.34),(.05,.85,.45),(.1,1.0,.66)],.19,p,n=10,taper=lambda t:1-.72*t)
    cap((-.32,-.04,.82),(-.56,-.2,.62),.095,p,.085); cap((.32,-.04,.82),(.58,-.24,1.08),.095,p,.085)
    cap((.6,-.28,.9),(.68,-.3,1.72),.032,'#ffffff'); 
    with at((.7,-.3,1.95)):
        cyl(.27,.12,(0,0,0),'#ff3d5a',(90,0,0),n=26,bev=.03)
        for k in range(6):
            a=k*math.pi/3; tube([(q*.24*math.cos(a+q*1.6),-.075,q*.24*math.sin(a+q*1.6)) for q in[.1,.4,.7,1]],.026,'#ffffff',n=5)
def pinata():
    cs=['#ff4f7b','#ffd23f','#35c6ff','#7ee05a','#b06bff']
    for k in range(9): box((.74+.014*(k%2),.36+.014*(k%2),.075),(0,0,-.3+k*.072),cs[k%5],bev=.012)
    for k in range(6): box((.26+.014*(k%2),.3+.014*(k%2),.075),(-.44,0,.25+k*.072),cs[(k+2)%5],bev=.012)
    box((.26,.24,.17),(-.62,0,.38),'#ff4f7b',bev=.03)
    for s in(-1,1): box((.06,.05,.2),(-.4,s*.09,.74),'#35c6ff',bev=.01); ball(.032,(-.6,s*.13,.5),'#16121f',n=6)
    for x in(-.27,.27):
        for y in(-.11,.11):
            for k in range(5): box((.14-.012*(k%2),.13-.012*(k%2),.075),(x,y,-.38-k*.072),cs[(k+3)%5],bev=.01)
    for k in range(5): box((.05-.004*(k%2),.05+.012*(k%2),.16),(.42+k*.03,0,.2-k*.07),cs[k],(0,-30,0),bev=.01)
CELL={}
def quad(name,w,h,loc,rot=(0,0,0)):
    """screen that shows a game cover at runtime; returned as its own node with 0-1 uv"""
    bm=bmesh.new(); v=[bm.verts.new(p) for p in[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)]]; bm.faces.new(v)
    p=CUR[0]; CUR[0]=name; NODES.setdefault(name,dict(objs=[],origin=Vector((0,0,0)),shadow=True,move=None,poke='shuffle',place=(0,0,0),see=0)); add(bm,CELL.get(name,'#8899ff'),1.4,False,GM[-1]@T(loc,rot)); CUR[0]=p
def cabinet(loc,yaw,c,trim,cover,scr='#88aaff'):
    CELL['cover_%d'%cover]=scr
    with at(loc,(0,0,yaw)):
        prof=[(.42,0),(.42,.85),(.52,.98),(.5,1.06),(.18,1.2),(.06,1.82),(.34,1.95),(.34,2.22),(-.36,2.22),(-.4,0)]
        for x in(-.45,.45): poly([(-a,b) for a,b in prof],.06,(x-.03,0,0),c,(90,0,90),bev=.012)
        box((.86,.72,.86),(0,.02,.43),'#1a1730',bev=.01); box((.86,.1,1.2),(0,.34,1.55),'#1a1730',bev=0)
        with at((0,-.34,1.07),(16,0,0)):
            box((.86,.36,.05),(0,0,0),trim,bev=.01); cap((-.22,0,.02),(-.22,0,.14),.018,'#dfe4f5',n=6); ball(.045,(-.22,0,.17),'#ff3d5a',n=10)
            for k in range(3): cyl(.032,.04,(.04+k*.11,.02*(k%2),.04),['#ffd23f','#35c6ff','#7ee05a'][k],n=10,glow=1)
        with at((0,-.115,1.52),(-11,0,0)):
            box((.86,.04,.66),(0,.03,0),'#0d0b18',bev=0); quad('cover_%d'%cover,.76,.605,(0,-.004,0))
        box((.86,.04,.24),(0,-.33,2.085),trim,bev=.01,glow=1.6); box((.86,.62,.05),(0,.0,2.2),c,bev=.01); box((.86,.4,.05),(0,-.16,1.95),'#1a1730',bev=0)
        box((.26,.02,.3),(0,-.36,.45),'#2c2848',bev=.01); 
        for x in(-.05,.05): box((.03,.02,.07),(x,-.375,.5),'#ffb03a',bev=0,glow=2)
COVER_GLOW=['#3c6a8c','#8a6844','#d9a36a','#58b8e0','#1fa0e8','#7a70c8','#8a5a78','#7a3038','#f0b050','#555a78','#2a4a9a','#cfe0a8','#e8e4da','#c01818','#8a4040','#a050c0','#304a78','#a8c868','#9a6a48','#2a8a98','#e0dcd4']
def plank(x0,x1,y0,y1,z,cs,n):
    w=(y1-y0)/n
    for k in range(n): box((x1-x0,w*.93,.05),((x0+x1)/2,y0+w*(k+.5),z),R.choice(cs),bev=.008)

def crate(x,y,z,h,yaw=0,c='#c98a4a',d='#9a5f2c',cross=True):
    with at((x,y,z),(0,0,yaw),h):
        box((.9,.9,.92),(0,0,.5),c,bev=.02)
        for i in(-1,1):
            for j in(-1,1): box((.15,.15,1.0),(i*.425,j*.425,.5),d,bev=.025)
        for a in range(4):
            with at((0,0,.5),(0,0,90*a)):
                for k in(-1,1): box((.7,.05,.14),(0,-.455,k*.43),d,bev=.012)
                if cross: box((.12,.03,.92),(0,-.455,0),d,(0,42,0),bev=.01)
        for k in(-1,1): box((.7,.14,.05),(0,k*.425,.965),d,bev=.012)
def barrel(x,y,z,h,c='#d9382a',band='#fff3df',label=None):
    with at((x,y,z),(0,0,0),h):
        lathe([(.3,0),(.33,.03),(.33,.3),(.355,.33),(.33,.36),(.33,.64),(.355,.67),(.33,.7),(.33,.95),(.3,.99),(.28,.96)],(0,0,0),c,n=22); cyl(.29,.02,(0,0,.955),c,n=22); cyl(.06,.05,(.12,-.1,.97),band,n=12)
        box((.3,.03,.24),(0,-.33,.5),band,bev=.012)
        if label: poly([(0,.09),(.085,-.06),(-.085,-.06)],.01,(0,-.345,.5),label,(90,0,0))
def extinguisher(x,y,z,h,yaw=0):
    with at((x,y,z),(0,0,yaw),h):
        lathe([(.17,0),(.19,.03),(.19,.6),(.14,.72),(.07,.76),(.06,.84)],(0,0,0),'#e8382f',n=20); box((.12,.02,.22),(0,-.19,.36),'#fff6ea',bev=.005); cyl(.05,.08,(0,0,.87),'#2a2630',n=10); cap((-.02,0,.93),(.2,0,.98),.022,'#2a2630',n=6); cap((-.02,0,.88),(.19,0,.88),.018,'#2a2630',n=6)
        tube([(-.05,0,.86),(-.2,-.02,.84),(-.27,-.03,.62),(-.25,-.03,.36)],.026,'#2a2630',n=7); cyl(.045,.12,(-.25,-.03,.3),'#2a2630',r2=.03,n=10)
def trophy(x,y,z,base='#fff6e6',ink='#d9541e',s=1,name='trophy'):
    with at((x,y,z),(0,0,0),s):
        box((.86,.74,.4),(0,0,.2),base,bev=.05,seg=2); text('1ST',.5,(0,-.375,.1),ink,align='CENTER',ext=.004,space=1.1)
        with joint(name,(0,0,.4),[dict(t='swing',ax='z',a=.3,s=1)],'spin'):
            g='#ffc53a'; lathe([(.19,0),(.19,.06),(.13,.09),(.045,.13),(.04,.26),(.12,.33),(.2,.44),(.235,.66),(.21,.66),(.17,.46),(0,.38)],(0,0,.0),g,n=24)
            for k in(-1,1): tube([(k*(.2+.13*math.sin(t)),0,.37+.25*(1-math.cos(t))/2) for t in [i*math.pi/9 for i in range(10)]],.025,g,n=7)
            poly([(.1*math.cos(a*math.pi/5+math.pi/2)*(1 if a%2==0 else .45),.1*math.sin(a*math.pi/5+math.pi/2)*(1 if a%2==0 else .45)) for a in range(10)],.03,(0,-.215,.55),'#fff0b0',(96,0,0))
def revolver(c='#4a5364',grip='#8a5230'):
    """points along +x, held at the origin"""
    soft((.36,.085,.13),(.16,0,.13),c,p=4,n=16); cyl(.04,.4,(.46,0,.155),c,(0,90,0),n=14); cyl(.045,.03,(.655,0,.155),'#6b768a',(0,90,0),n=14); cyl(.022,.012,(.672,0,.155),'#14141c',(0,90,0),n=10); cap((.3,0,.09),(.52,0,.1),.018,c,n=8); box((.03,.02,.04),(.62,0,.215),c,bev=.005)
    cyl(.088,.17,(.15,0,.13),'#6b768a',(0,90,0),n=14,bev=.012)
    for k in range(6): a=k*math.pi/3; cyl(.02,.176,(.15,.06*math.cos(a),.13+.06*math.sin(a)),'#343c4a',(0,90,0),n=8)
    soft((.12,.085,.27),(-.035,0,-.03),grip,p=3.2,rot=(0,18,0),n=14); cap((.03,0,.17),(-.055,0,.225),.018,c,n=6); tube([(.06,0,.05),(.08,0,-.03),(.03,0,-.06)],.012,c,n=6)
def drone(loc,yaw=0,s=1,name='drone'):
    d='#2b2a35'; g='#454354'
    with at(loc,(0,0,yaw),s):
        with joint(name,(0,0,0),[dict(t='bob',a=.1,s=1.4),dict(t='swing',ax='y',a=.1,s=.9),dict(t='swing',ax='x',a=.06,s=1.2)],'shake'):
            soft((.62,.5,.26),(0,0,.02),d,p=3.4); soft((.4,.34,.14),(0,.02,.15),g,p=3); soft((.36,.1,.16),(0,-.22,-.06),'#1a1922',p=3.6,n=16)
            for i in range(4):
                for j in range(2): ball(.028,(-.105+i*.07,-.275,-.03-j*.065),'#ff3d3d',n=8,glow=5)
            cyl(.07,.1,(0,-.02,-.16),'#1a1922',n=14); ball(.055,(0,-.05,-.22),'#8fd8ff',n=12,glow=1)
            for i,a in enumerate((45,135,225,315)):
                x,y=.62*math.cos(math.radians(a)),.62*math.sin(math.radians(a))
                cap((x*.35,y*.35,.06),(x,y,.1),.05,g,.042); cyl(.085,.15,(x,y,.13),d,n=16,bev=.015); ball(.03,(x,y,.045),['#ff3d3d','#5affc0','#5affc0','#ff3d3d'][i],n=8,glow=4); cap((x*.55,y*.55,-.02),(x*.7,y*.7,-.22),.025,d,n=6)
                with joint(f'{name}.p{i}',(x,y,.235),[dict(t='spin',ax='z',s=19 if i%2 else -19)]):
                    ball(.045,(x,y,.235),'#ff7a4d',(1,1,.7),n=10)
                    for k in(0,1): 
                        with at((x,y,.235),(0,0,180*k+20)): soft((.36,.085,.022),(.2,0,0),'#8a8798',p=2.6,rot=(12,0,0),n=14)
def candy(x,y,z,s=1,yaw=0,c='#ff4f7b'):
    with at((x,y,z),(0,0,yaw),s):
        ball(.13,(0,0,.1),c,(1.35,1,1),n=16)
        for k in(-1,1): lathe([(.025,0),(.05,.05),(.12,.14),(.1,.14)],(k*.15,0,.1),c,rot=(0,90*k,0),n=10,angle=20); tube([(k*.06,.115*math.cos(a),.1+.115*math.sin(a)) for a in [2*math.pi*i/14 for i in range(14)]],.018,'#ffffff',n=5,closed=True)
def pinet(x,y,s,c='#2f9d6a',t='#7a4a30'):
    cyl(.06*s,.3*s,(x,y,.15*s),t,n=8)
    for k in range(3): lathe([((.38-.09*k)*s,0),((.36-.09*k)*s,.03*s),(0,.42*s)],(x,y,(.24+.24*k)*s),c,n=11,angle=20)

def metalcrate(x,y,z,h,yaw=0,c='#8fa0ae',d='#5d6b7a'): crate(x,y,z,h,yaw,c,d,False)
def bowlingpin(x,y,z,h):
    with at((x,y,z),(0,0,0),h): lathe([(.1,0),(.13,.04),(.17,.3),(.13,.55),(.075,.7),(.095,.84),(.06,.96),(0,1)],(0,0,0),'#fff6ee',n=18); lathe([(.1,0),(.084,.05)],(0,0,.63),'#e8382f',n=18)
def office(x,y,w,d,h,c,trim,rows=6,win='#22335c',z=.03):
    box((w,d,h),(x,y,z+h/2),c,bev=.02); box((w+.08,d+.08,.09),(x,y,z+h),trim,bev=.02); box((w*.4,d*.4,.18),(x+w*.12,y,z+h+.12),trim,bev=.02)
    n=max(2,round(w/.24)); m=max(2,round(d/.24)); q=h/rows
    for k in range(rows):
        for i in range(n): box((w/n*.62,.04,q*.55),(x-w/2+w/n*(i+.5),y-d/2,z+q*(k+.52)),win,bev=.008)
        for i in range(m): box((.04,d/m*.62,q*.55),(x+w/2,y-d/2+d/m*(i+.5),z+q*(k+.52)),win,bev=.008)
def humvee(c='#7a9a4a',d='#55702f',g='#bfe0ff'):
    """points along +x"""
    k='#1d1f2b'
    for x in(-.62,.64):
        for y in(-.42,.42):
            lathe([(.1,-.1),(.25,-.1),(.29,-.06),(.29,.06),(.25,.1),(.1,.1)],(x,y,.29),k,rot=(90,0,0),n=20); cyl(.13,.215,(x,y,.29),'#aab4c8',(90,0,0),n=12,bev=.02)
    soft((2.15,.86,.42),(0,0,.52),c,p=5,n=26); soft((1.26,.84,.52),(-.32,0,.88),c,p=4.2,n=26,taper=(1.04,.86)); soft((.75,.78,.13),(.68,0,.74),d,p=4.5)
    box((.05,.62,.27),(.325,0,.91),g,(0,-14,0),bev=.02)
    for s in(-1,1):
        for x in(-.62,-.12): box((.4,.05,.24),(x,s*.392,.93),g,(s*7,0,0),bev=.03)
        cap((-.95,s*.46,.4),(.95,s*.46,.4),.035,d,n=8); ball(.075,(1.06,s*.28,.58),'#fff3c4',(.5,1,1),n=14,glow=3)
        for x in(-.62,.64): tube([(x+.36*math.cos(a),s*.42,.32+.36*math.sin(a)) for a in [math.pi*i/10 for i in range(11)]],.045,d,n=7)
    box((.1,.95,.13),(1.06,0,.36),k,bev=.03); cyl(.29,.13,(-1.1,0,.72),k,(0,90,0),n=20,bev=.03); soft((.5,.5,.09),(-.34,0,1.16),d,p=4)
