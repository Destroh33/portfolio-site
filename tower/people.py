"""Every character in the tower is built here, out of the same few soft shapes, so they look like one family.
A body is about 1.75 tall, faces -y and stands on z=0. Give it a name to make it breathe, wave and react to clicks."""
from kit import *
import kit
INK='#17131d'
STAND=[((-.11,0,.6),(-.13,-.02,.33),(-.13,.0,.09)),((.11,0,.6),(.13,-.02,.33),(.13,.0,.09))]
STRIDE=[((-.11,0,.6),(-.13,-.24,.4),(-.13,-.32,.12)),((.11,0,.6),(.12,.06,.34),(.12,.3,.13))]
RUN=[((-.11,0,.6),(-.13,-.36,.52),(-.13,-.34,.16)),((.11,0,.6),(.12,.12,.32),(.12,.5,.38))]
DOWN=[((-.25,0,.4),(-.34,.02,.17),(-.33,-.07,-.04)),((.25,0,.4),(.34,.02,.17),(.33,-.07,-.04))]
SWINGARMS=[((-.25,0,.4),(-.33,.15,.2),(-.3,.12,-.02)),((.25,0,.4),(.33,-.12,.2),(.3,-.3,.12))]
WAVE=[DOWN[0],((.25,0,.4),(.44,-.06,.44),(.5,-.12,.72))]
BREATHE=[dict(t='breathe',a=.018,s=2.1)]
def face(skin,z=0,x=.115,y=-.255,r=.036,mouth='smile',brow=None,cheeks=None,mc='#5a2a20'):
    for s in(-1,1):
        soft((r*2,.03,r*2.5),(s*x,y,z),INK,p=2,n=12); ball(r*.3,(s*x-r*.35,y-.014,z+r*.5),'#ffffff',n=6,glow=1.2)
        if brow: cap((s*(x-.055),y-.012,z+.095),(s*(x+.055),y+.004,z+.09),.019,brow,n=6)
        if cheeks: ball(.05,(s*(x+.075),y+.035,z-.085),cheeks,(1,.35,.7),n=10)
    if mouth=='smile': tube([(-.07+.14*i/8,y-.004-.012*math.sin(math.pi*i/8),z-.12-.035*math.sin(math.pi*i/8)) for i in range(9)],.012,mc,n=5)
    elif mouth=='flat': cap((-.05,y,z-.13),(.05,y,z-.13),.011,mc,n=5)
def head(skin,z=0,ears=True,size=(.56,.52,.56),p=2.7):
    soft(size,(0,0,z),skin,p=p,taper=(.9,1.02))
    if ears:
        for s in(-1,1): soft((.09,.1,.15),(s*size[0]*.51,.02,z-.03),skin,p=2.2,n=12)
def glasses(z,x=.118,y=-.268,w=.17,h=.115,c='#22202b'):
    for s in(-1,1): tube([(s*x+w/2*math.copysign(abs(math.cos(a))**.5,math.cos(a)),y-.012+.03*abs(s*x+w/2*math.cos(a)),z+h/2*math.copysign(abs(math.sin(a))**.5,math.sin(a))) for a in [2*math.pi*i/20 for i in range(20)]],.0125,c,n=6,closed=True); cap((s*(x+w/2),y,z+.02),(s*.285,-.02,z+.02),.011,c,n=5)
    cap((-.035,y-.012,z+.015),(.035,y-.012,z+.015),.012,c,n=5)
def shorthair(c,z):
    soft((.6,.56,.4),(0,.03,z+.14),c,p=2.6); soft((.58,.3,.44),(0,.14,z+.0),c,p=2.6)
    for x,q in((-.16,.1),(.0,.13),(.16,.1)): soft((.24,.2,.16),(x,-.2,z+.2+q*.3),c,p=2.4,rot=(20,0,x*60),n=14)
def person(loc=(0,0,0),yaw=0,s=1,skin='#c98d64',shirt='#8a8f9a',sleeve=None,pants='#2b3350',shoe='#f4f1ea',hair='#2a1c18',legs=None,arms=None,lean=0,head_=None,extra=None,back=None,name=None,poke='jump',brow=None,mouth='smile',cheeks=None,short=True,nod=1,wave=None,hand=None,torso=None,build=1,sync=0,look=0):
    """legs and arms are three points each: hip knee foot, shoulder elbow hand (arms are measured from the hip)"""
    L=legs or STAND; A=arms or DOWN; hz=.92
    def J(part,p,mv): return joint(f'{name}.{part}',p,move=mv) if name else kit.at()
    with at(loc,(0,0,yaw),s):
        base=joint(name,(0,0,0),move=[dict(BREATHE[0],ph=sync)],poke=poke) if name else kit.at()
        with base:
            for a,k,f in L:
                cap(a,k,.108*build,pants,.1); cap(k,(f[0],f[1],f[2]+.02),.094,pants,.086,n=12); soft((.19,.31,.15),(f[0],f[1]-.05,f[2]-.015),shoe,p=2.8,n=16)
            with at((0,0,.6),(lean,0,0)):
                if torso: torso()
                else:
                    soft((.52*build,.36*build,.6),(0,0,.22),shirt,p=3,taper=(.92,1.0)); soft((.47*build,.34*build,.24),(0,0,-.04),pants,p=2.8,n=18)
                if back: back()
                for i,(a,k,h) in enumerate(A):
                    sd='lr'[i]
                    with J(sd,a,[dict(t='swing',ax='x',a=.045,s=2.1,ph=sync+1.2*i)] if wave!=sd else [dict(t='wave',ax='y',a=.24,s=7,every=5.2)]):
                        cap(a,k,.085*build,sleeve or shirt,.076); cap(k,tuple(Vector(k).lerp(Vector(h),.75)),.066,sleeve if hand=='long' else skin,.06); ball(.085,h,skin,(1,1,1.05),n=14)
                        if extra and extra.get(sd): 
                            with at(h): extra[sd]()
                cap((0,.0,.46),(0,.0,.62),.1,skin,n=12)
                with J('h',(0,0,.55),[dict(t='swing',ax='y',a=.045*nod,s=1.3,ph=sync),dict(t='swing',ax='z',a=.1*nod,s=.8,ph=sync+1)]):
                    with at((0,-.01,hz-.12),(0,0,look)):
                        if head_: head_()
                        else:
                            head(skin); face(skin,brow=brow or hair,mouth=mouth,cheeks=cheeks)
                            if short and hair: shorthair(hair,0)
def krishna(loc=(0,0,0),yaw=0,s=1,name='krishna',look=0,poke='jump',wave='r'):
    sk='#b67a4e'; h='#17120f'; hi='#2a2220'
    def hd():
        soft((.52,.49,.62),(0,0,-.01),sk,p=2.7,taper=(.86,1.02),n=26)
        for k in(-1,1):
            soft((.08,.1,.16),(k*.265,.02,-.03),sk,p=2.2,n=14); soft((.052,.03,.075),(k*.108,-.238,.03),INK,p=2,n=14); ball(.012,(k*.108-.012,-.257,.05),'#ffffff',n=6,glow=1.3)
            cap((k*.055,-.246,.138),(k*.165,-.228,.13),.021,h,.016,n=8)
        glasses(.028,x=.112,y=-.268,w=.186,h=.13,c='#4a3f3b')
        soft((.07,.1,.1),(0,-.262,-.045),sk,p=2.2,n=14)
        W=[(.095*math.cos(a),.078*math.sin(a)) for a in [math.pi+math.pi*i/14 for i in range(15)]]
        poly(W,.03,(0,-.215,-.125),'#fffaf2',(90,0,0)); tube([(x*1.02,-.249+abs(x)*.1,-.125+z*1.03) for x,z in W],.0085,'#7a3b2a',n=6); cap((-.1,-.241,-.124),(.1,-.241,-.124),.0085,'#7a3b2a',n=6)
        soft((.55,.47,.27),(0,.05,.215),h,p=2.5,n=26); soft((.54,.24,.42),(0,.155,.07),h,p=2.5); soft((.4,.16,.24),(0,.17,-.17),h,p=2.3)
        for k in(-1,1):
            q=1 if k>0 else .92
            lock([(-.015,-.12,.34),(k*.09,-.235,.335),(k*.185,-.265,.265),(k*.225,-.235,.185),(k*.285,-.215,.15)],.052,h)
            lock([(-.015,-.07,.365),(k*.13,-.17,.37),(k*.24,-.185,.29),(k*.28,-.14,.16),(k*.285,-.125,.08),(k*.35,-.115,.045)],.058,hi if k>0 else h)
            lock([(-.015,.0,.375),(k*.15,-.07,.385),(k*.275,-.07,.285),(k*.305,-.035,.12),(k*.36*q,-.02,.05)],.062,h)
            lock([(-.0,.07,.37),(k*.18,.04,.36),(k*.29,.08,.2),(k*.3,.12,.02),(k*.315,.12,-.09),(k*.4*q,.1,-.12)],.068,hi if k<0 else h)
            lock([(k*.06,.15,.33),(k*.22,.16,.2),(k*.275,.17,.0),(k*.245,.15,-.15),(k*.27,.13,-.23),(k*.36,.1,-.245)],.066,h)
            lock([(k*.05,.22,.22),(k*.16,.25,.05),(k*.15,.22,-.13),(k*.13,.2,-.25),(k*.21,.2,-.34)],.07,h)
        lock([(-.02,-.14,.34),(-.07,-.24,.315),(-.115,-.272,.25),(-.09,-.28,.195),(-.06,-.275,.18)],.02,h)
        for (x,y,q) in[(-.06,.04,-.1),(.07,.06,.11),(.0,.13,-.06)]: lock([(x,y,.35),(x+q*.5,y-.02,.405),(x+q*1.4,y+.01,.405)],.03,h)
    def tor():
        soft((.58,.36,.62),(0,0,.22),'#b3a9a4',p=3.2,taper=(.84,1.04)); soft((.46,.33,.24),(0,0,-.05),'#2a3047',p=2.8,n=18); tube([(.125*math.cos(a),.115*math.sin(a)-.005,.51+.015*math.sin(a)) for a in [2*math.pi*i/18 for i in range(18)]],.03,'#5f5653',n=7,closed=True)
    def pack():
        soft((.44,.24,.54),(0,.26,.25),'#2b2a33',p=3.4); soft((.3,.08,.22),(0,.375,.14),'#3a3945',p=3.2,n=16)
        for k in(-1,1): tube(curve([(k*.16,.2,.42),(k*.17,.1,.52),(k*.18,-.04,.535),(k*.185,-.17,.43),(k*.195,-.205,.26),(k*.23,-.16,.08),(k*.275,-.02,.0),(k*.24,.16,.02)]),.036,'#24232c',n=8)
    person(loc,yaw,s,skin=sk,shirt='#b3a9a4',sleeve='#675d5a',pants='#2a3047',shoe='#f4f1ea',arms=[((-.29,0,.4),(-.39,.02,.17),(-.37,-.09,-.03)),((.29,0,.4),(.48,-.08,.4),(.55,-.14,.68))] if wave=='r' else [((-.29,0,.4),(-.55,-.12,.32),(-.68,-.22,.58)),((.29,0,.4),(.37,.0,.17),(.33,-.09,-.03))],head_=hd,torso=tor,back=pack,name=name,wave=wave,look=look,poke=poke)
def gills(c,tip,z=0,x=.36,s=1):
    for k in(-1,1):
        for j,(dz,an,l) in enumerate([(.15,42,.34),(.0,12,.38),(-.13,-6,.32)]):
            a=math.radians(an); x0,z0=k*(x-.05),z+dz; ex,ez=x0+k*l*s*math.cos(a),z0+l*s*math.sin(a)
            tube([(x0-k*.06,.04,z0),((x0+ex)/2,.06,(z0+ez)/2+.02),(ex,.05,ez)],.042*s,c,n=8,taper=lambda t:1-.4*t); ball(.036*s,(ex,.05,ez),c,n=8)
            for q in range(4):
                t=.3+q*.2; cx,cz=x0+(ex-x0)*t,z0+(ez-z0)*t
                for d in(-1,1): cap((cx,.05,cz),(cx-d*math.sin(a)*.09*k*s+k*.035,.04,cz+d*math.cos(a)*.09*s+.012),.02*s,tip,.011*s,n=6)
def axohead(sk='#e9c3dc',gl='#d987b4',tip='#c9608f'):
    soft((.78,.58,.52),(0,0,0),sk,p=2.7,taper=(1.0,.94)); gills(gl,tip)
    for k in(-1,1): soft((.075,.05,.1),(k*.25,-.255,.03),INK,p=2,n=12); ball(.014,(k*.25-.014,-.283,.055),'#ffffff',n=6,glow=1.2); ball(.055,(k*.31,-.2,-.09),'#f0a0c4',(1,.4,.7),n=10)
    tube([(-.13+.26*i/8,-.29+.012*abs(i-4)/4,-.075-.03*math.sin(math.pi*i/8)) for i in range(9)],.0115,'#7a3a5a',n=5)
def storkhead():
    g='#c9cdd2'
    cap((0,.02,-.32),(0,.0,-.05),.1,g,.13); soft((.42,.46,.4),(0,.0,.04),g,p=2.4)
    lathe([(.12,0),(.105,.12),(.07,.34),(.03,.56),(0,.62)],(0,-.17,.0),'#ff8f2e',rot=(100,0,0),n=14)
    cap((0,-.3,-.022),(0,-.7,-.095),.008,'#b8541a',n=4)
    for k in(-1,1): soft((.03,.075,.075),(k*.2,-.11,.08),INK,p=2,n=10); cap((k*.195,-.17,.15),(k*.2,-.04,.13),.02,'#8b9198',n=6)
    for a in(-1,0,1): lock([(a*.03,.1,.2),(a*.07,.2,.3),(a*.12,.32,.3)],.045,'#8b9198')
def suit(shirt='#ffffff',jacket='#23222c',tie='#d9382a'):
    soft((.54,.38,.62),(0,0,.22),jacket,p=3,taper=(.95,1.02)); poly([(-.1,.0),(.1,.0),(.0,-.3)],.03,(0,-.165,.5),shirt,(80,0,0)); poly([(-.03,.0),(.03,.0),(.045,-.2),(0,-.26),(-.045,-.2)],.02,(0,-.192,.49),tie,(80,0,0))
    for k in(-1,1): poly([(0,0),(k*.12,.02),(k*.1,-.16),(k*.02,-.34)],.022,(0,-.187,.5),'#34323f',(80,0,0))
    soft((.48,.36,.22),(0,0,-.05),jacket,p=2.8,n=18)
def soldierhead(helmet='#66713f',dark='#4b5430'):
    soft((.52,.5,.54),(0,0,0),'#3a332e',p=2.7); soft((.62,.62,.42),(0,.03,.14),helmet,p=2.5); lathe([(.345,0),(.36,.02),(.33,.05)],(0,.03,.05),dark,n=26)
    for k in(-1,1):
        cyl(.095,.06,(k*.12,-.265,.03),'#1d1918',(90,0,0),n=18); cyl(.075,.02,(k*.12,-.3,.03),'#ffb53a',(90,0,0),n=18,glow=1.8); cap((k*.27,.0,.02),(k*.22,-.08,-.22),.02,dark,n=6)
    cyl(.105,.15,(0,-.3,-.13),'#2a2624',(78,0,0),n=18,r2=.085); cyl(.07,.1,(.15,-.27,-.15),'#6b645c',(70,0,28),n=14)
def magehead():
    p='#7a45d0'; d='#5a2fa8'; g='#ffc53a'
    soft((.62,.56,.52),(0,0,0),'#2a1a3a',p=2.5)
    for k in(-1,1): poly([(-.085,.045),(.08,.09),(.05,-.05),(-.03,-.07)] if k<0 else [(.085,.045),(-.08,.09),(-.05,-.05),(.03,-.07)],.02,(k*.14,-.272,-.02),'#ffd75a',(86,0,k*8),glow=3.4)
    lathe([(.62,.0),(.64,.025),(.6,.055),(.36,.1),(.335,.12)],(0,0,.15),p,n=30); lathe([(.352,0),(.345,.1)],(0,0,.245),g,n=28)
    P=[(0,0,.33),(0,.01,.55),(.01,.04,.75),(.05,.1,.92),(.12,.17,1.03),(.2,.2,1.06)]; tube(P,.325,p,n=18,taper=lambda t:max(.07,(1-t)**.92)); tube([(.325*(1-.33)*.99*math.cos(a),.02+.325*.66*math.sin(a),.62) for a in [2*math.pi*i/18 for i in range(18)]],.018,d,n=5,closed=True)
    ball(.05,(.22,.2,1.05),g,n=10,glow=1.2)
def mage(loc,yaw,s=1,name='wizard'):
    p='#7a45d0'; d='#54309c'; ink='#2a1a3a'; g='#ffc53a'
    def tor():
        lathe([(.2,.5),(.255,.34),(.27,.1),(.3,-.12),(.36,-.3)],(0,0,0),p,n=22)
        for i in range(9): a=2*math.pi*i/9; q=.3; poly([(-.13,.1),(.13,.1),(.1,-.04),(.0,-.17-.05*(i%2)),(-.1,-.04)],.03,((q+.075)*math.cos(a),(q+.075)*math.sin(a),-.3),p if i%2 else d,(84,0,math.degrees(a)+90))
        lathe([(.285,0),(.3,.03),(.3,.09),(.28,.12)],(0,0,.02),g,n=24); soft((.15,.05,.15),(0,-.295,.08),'#ff8f2e',p=4,n=12)
        lathe([(.31,0),(.32,.05),(.2,.16)],(0,0,.4),d,n=22)
        for k in(-1,1):
            tube([(k*.22,-.03,.17),(k*.4,-.1,.12),(k*.4,-.22,-.02),(k*.24,-.32,.02)],.048,ink,n=8); ball(.07,(k*.23,-.33,.02),ink,n=12); cyl(.062,.06,(k*.4,-.17,.05),g,(60,0,0),n=12)
    def staff():
        cap((0,0,-.78),(0,0,.75),.034,'#8a5230',n=8); lock([(0,0,.68),(.1,0,.82),(.02,0,1.0),(-.09,0,.93)],.04,'#8a5230',tip=.4); lathe([(0,-.17),(.085,0),(0,.19)],(0,0,.93),'#ff6fd8',n=6,glow=3,angle=10)
    def cape():
        bm=bmesh.new(); n=10; V={}
        for i in range(n+1):
            for j in range(6):
                u=i/n*2-1; t=j/5; a=math.radians(90-u*(62+16*t)); r=.24+.25*t+.02*math.cos(u*14); V[i,j]=bm.verts.new((r*math.cos(a),r*math.sin(a),.47-.95*t-(.1 if j==5 and i%2 else 0)))
        for i in range(n):
            for j in range(5): bm.faces.new((V[i,j],V[i+1,j],V[i+1,j+1],V[i,j+1]))
        bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.03); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); add(bm,'#4a2a8c',0,True,GM[-1],40)
    person(loc,yaw,s,skin=ink,shirt=p,sleeve=p,pants=ink,shoe='#3a2550',arms=[((-.24,0,.38),(-.5,-.1,.24),(-.73,-.3,.3)),((.24,0,.38),(.42,-.12,.34),(.52,-.34,.5))],head_=magehead,torso=tor,back=cape,name=name,extra=dict(l=staff,r=lambda: ball(.09,(0,-.02,.14),'#ff6fd8',n=12,glow=4)))

def agenthead():
    k='#e6b48f'
    head(k); soft((.6,.56,.3),(0,.05,.19),'#1c2330',p=2.8); soft((.58,.28,.42),(0,.15,.04),'#1c2330',p=2.8); soft((.4,.16,.12),(-.06,-.2,.24),'#1c2330',p=2.6,rot=(10,0,0))
    soft((.5,.07,.13),(0,-.265,.03),'#0c0d14',p=4.5); cap((-.24,-.27,.05),(-.1,-.305,.055),.008,'#8fa0c0',n=4); cap((.29,.0,.04),(.24,-.24,.04),.013,'#0c0d14',n=5); cap((-.29,.0,.04),(-.24,-.24,.04),.013,'#0c0d14',n=5)
    cap((-.055,-.265,-.13),(.055,-.265,-.13),.012,'#8a4a3a',n=5); tube([(.29,.03,-.02),(.31,.06,-.14),(.25,.09,-.24)],.012,'#dfe6ef',n=5)
def subjecthead():
    k='#e0ac86'; h='#1b1512'
    head(k); soft((.6,.54,.32),(0,.05,.18),h,p=2.6); soft((.6,.26,.66),(0,.17,-.08),h,p=2.6)
    for q in(-1,1): lock([(0,-.08,.35),(q*.2,-.24,.3),(q*.3,-.17,.05),(q*.3,-.1,-.3)],.075,h)
    soft((.5,.14,.2),(0,-.24,.03),'#26302b',p=4); soft((.42,.03,.12),(0,-.315,.03),'#00ff3c',p=5,glow=3.6)
    ball(.045,(0,-.265,-.14),'#7a3a30',(1,.4,1.2),n=10)
def gown():
    lathe([(.19,.52),(.25,.44),(.26,.1),(.3,-.2),(.35,-.42),(.33,-.42)],(0,0,0),'#e8f1ea',n=22); cap((0,-.26,.42),(0,-.32,-.3),.008,'#b8c8be',n=4)
    for z in(.3,.05): ball(.022,(.03,-.27-.1*(.3-z)*.5,z),'#8fa498',n=6)
def alien(loc,yaw,s=1,name='mascot'):
    """the U.F. Zoo mascot"""
    c='#c8f000'; b='#22c3ee'; y='#fff04a'
    with at(loc,(0,0,yaw),s):
        with joint(name,(0,0,0),move=[dict(t='breathe',a=.03,s=2.4)],poke='jump'):
            for k in(-1,1):
                cap((k*.17,0,.3),(k*.18,-.01,.1),.075,c,.06)
                for t in(-1,0,1): cap((k*.18,-.01,.06),(k*.18+t*.075,-.13+.03*abs(t),.035),.03,c,.022,n=7)
            soft((.8,.62,.72),(0,0,.52),c,p=2.3,taper=(1.06,.86))
            with joint(name+'.t',(.12,.26,.36),[dict(t='swing',ax='y',a=.2,s=3)]):
                for q,(x,z,l) in enumerate([(.55,.62,1),(.68,.4,1),(.58,.2,.9)]): lock([(.1,.24,.36),(.3,.4,.36+.04*(1-q)),(x*.85,.44,z*.95),(x,.42,z)],.13,b,tip=.72); ball(.1,(x,.42,z),b,n=12)
            with joint(name+'.l',(-.34,-.06,.72),[dict(t='swing',ax='x',a=.1,s=2.4)]):
                cap((-.34,-.06,.72),(-.5,-.16,.52),.075,c,.065)
                for t in(-1,0,1): cap((-.5,-.17,.5),(-.53+t*.06,-.24,.43+.02*abs(t)),.028,c,.022,n=7)
            with joint(name+'.r',(.36,-.06,.74),[dict(t='wave',ax='y',a=.26,s=8,every=3.4)]):
                cap((.36,-.08,.7),(.69,-.24,.8),.075,c,.065)
                for t in(-1,0,1): cap((.7,-.25,.82),(.745+t*.075,-.29,.92-.03*abs(t)),.028,c,.022,n=7)
            with joint(name+'.h',(0,0,.86),[dict(t='swing',ax='y',a=.06,s=1.7)]):
                with at((0,-.02,1.3)):
                    soft((1.12,.86,.92),(0,0,0),c,p=2.35,taper=(1.04,.92))
                    for k in(-1,1):
                        tube([(k*.26,.0,.38),(k*.29,.0,.54),(k*.33,-.01,.66)],.05,c,n=9,taper=lambda t:1.25-.55*t); ball(.066,(k*.335,-.01,.69),c,n=12)
                        with joint(name+f'.f{k}',(k*.5,.04,.12),[dict(t='swing',ax='y',a=.1*k,s=5)]):
                            for q,(x,z) in enumerate([(.36,.42),(.52,.24),(.54,.03),(.4,-.14)]): lock([(k*.46,.05,.1),(k*(.5+x*.35),.08,.1+(z-.1)*.55),(k*(.5+x*.8),.08,z*.95),(k*(.5+x),.05,z)],.105,b,tip=.75); ball(.082,(k*(.5+x),.05,z),b,n=12)
                        soft((.085,.05,.12),(k*.24,-.405,.06),INK,p=2,n=12); ball(.02,(k*.24-.02,-.435,.095),'#ffffff',n=6,glow=1.2); ball(.13,(k*.4,-.3,-.13),y,(1,.45,.8),n=14)
                    lathe([(.0,-.02),(.115,-.02),(.135,.0),(.13,.02)],(0,-.405,-.09),INK,rot=(84,0,0),n=20); lathe([(0,.0),(.11,.0),(.1,.03),(0,.045)],(0,-.42,-.09),b,rot=(84,0,0),n=20)
                    cap((.17,-.4,.235),(.33,-.35,.25),.02,INK,n=6)

def beast(loc,yaw,s=1,c='#ffffff',belly=None,ear=None,name=None,move=None,poke='jump',stripes=None,mane=None,snout='#2a2630',long=False,tail=True,arms=False):
    """any four legged animal"""
    with at(loc,(0,0,yaw),s):
        with (joint(name,(0,0,0),move=move or [dict(t='breathe',a=.03,s=2)],poke=poke) if name else kit.at()):
            hz=.72 if long else .5
            for x in(-.16,.16):
                for y in(-.25,.27): cap((x,y,hz-.05),(x,y,.09),.085 if not long else .06,c,.07 if not long else .05); soft((.16,.2,.12),(x,y-.02,.06),snout if long else c,p=2.8,n=12)
            soft((.52,.86,.48) if not long else (.42,.82,.42),(0,0,hz+.1),c,p=2.5)
            if stripes:
                for y in(-.26,-.1,.06,.22): tube([(.212*math.cos(a)*1.02,y+.03*math.sin(3*a),hz+.1+.212*math.sin(a)*1.02) for a in [math.pi*i/10-.25 for i in range(13)]],.026,stripes,n=5,taper=lambda t:max(.15,math.sin(math.pi*t)))
            H=(0,-.5,hz+(.62 if long else .34))
            if long: cap((0,-.33,hz+.18),(0,-.46,hz+.55),.13,c,.12)
            if mane: lock([(0,-.18,hz+.34),(0,-.32,hz+.6),(0,-.42,hz+.86),(0,-.56,hz+.94)],.075,mane,tip=.4)
            with (joint(name+'.h',(0,-.36,hz+.3),[dict(t='swing',ax='y',a=.08,s=1.6),dict(t='swing',ax='x',a=.06,s=1.1)]) if name else kit.at()):
                with at(H):
                    soft((.44,.42,.38) if not long else (.27,.44,.28),(0,0,0),c,p=2.4); soft((.22,.2,.17) if not long else (.2,.18,.18),(0,-.23,-.06),belly or c,p=2.4,n=14); soft((.09,.05,.06),(0,-.33 if not long else -.315,-.02),snout,p=2.2,n=10)
                    for k in(-1,1):
                        soft((.045,.03,.065),(k*(.12 if not long else .1),-.2 if not long else -.15,.05),INK,p=2,n=10)
                        if long: lock([(k*.07,.08,.12),(k*.1,.09,.24),(k*.11,.09,.3)],.045,c)
                        else: ball(.085,(k*.17,.04,.16),ear or c,(1,.6,1),n=12)
            if tail: tube([(0,.42,hz+.15),(0,.52,hz+.1),(0,.56,hz-.05)],.035 if long else .06,mane or c,n=7)
def monkey(loc,yaw,s=1,name='monkey',move=None):
    c='#a8683e'; f='#f0c49a'
    with at(loc,(0,0,yaw),s):
        with joint(name,(0,0,0),move=move or [dict(t='hop',a=.1,s=3)],poke='jump'):
            for k in(-1,1): cap((k*.1,0,.22),(k*.14,-.08,.08),.07,c); soft((.14,.2,.1),(k*.14,-.12,.05),f,p=2.6,n=12)
            soft((.4,.34,.46),(0,0,.38),c,p=2.4); soft((.26,.1,.3),(0,-.14,.36),f,p=2.3,n=16)
            with joint(name+'.l',(-.18,0,.5),[dict(t='wave',ax='y',a=.4,s=9,every=2.9)]): cap((-.18,0,.5),(-.38,-.03,.66),.055,c); cap((-.38,-.03,.66),(-.36,-.05,.88),.05,c); ball(.06,(-.36,-.05,.9),f,n=10)
            cap((.18,0,.5),(.32,-.1,.32),.055,c); ball(.06,(.33,-.12,.3),f,n=10)
            tube([(0,.15,.28),(.1,.34,.26),(.3,.4,.4),(.36,.36,.6),(.26,.34,.68),(.2,.35,.58)],.032,c,n=7)
            with at((0,-.02,.8)):
                soft((.46,.4,.42),(0,0,0),c,p=2.3); soft((.36,.14,.32),(0,-.15,-.03),f,p=2.2,n=16)
                for k in(-1,1): ball(.09,(k*.24,.02,.0),f,(.5,.8,1),n=12); soft((.045,.03,.065),(k*.075,-.23,.03),INK,p=2,n=10)
                tube([(-.06+.12*i/6,-.225,-.09-.03*math.sin(math.pi*i/6)) for i in range(7)],.01,INK,n=5)
def visitor(loc,c,kind=0,s=1,name=None,ph=0):
    """little alien tourists"""
    with at(loc,(0,0,(kind*70)%360-60),s):
        with (joint(name,(0,0,0),move=[dict(t='hop',a=.06,s=3.2+kind*.4,ph=ph)],poke='jump') if name else kit.at()):
            if kind%3==0: soft((.26,.24,.34),(0,0,.17),c,p=2.3,n=16); ball(.075,(0,-.1,.22),'#ffffff',n=12); ball(.036,(0,-.165,.22),INK,n=8); cap((0,0,.32),(0,0,.44),.012,c,n=5); ball(.032,(0,0,.46),'#fff04a',n=8,glow=2)
            elif kind%3==1:
                soft((.22,.2,.4),(0,0,.24),c,p=2.4,n=16,taper=(1.1,.8))
                for k in(-1,1): ball(.05,(k*.055,-.07,.34),'#ffffff',n=10); ball(.024,(k*.055,-.115,.34),INK,n=8); cap((k*.05,0,.42),(k*.09,0,.52),.012,c,n=5); ball(.024,(k*.09,0,.53),c,n=8)
            else:
                soft((.32,.26,.24),(0,0,.16),c,p=2.2,n=16)
                for k in(-1,0,1): cap((k*.09,0,.24),(k*.12,0,.34),.014,c,n=5); ball(.045,(k*.12,-.01,.37),'#ffffff',n=10); ball(.02,(k*.12,-.05,.37),INK,n=8)
