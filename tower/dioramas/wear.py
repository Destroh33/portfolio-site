from props import *

def strap(c,r=.034,w=.315,z=0): tube([(w*math.cos(a),.03,z+.44*math.sin(a)) for a in [math.pi*i/16 for i in range(17)]],r,c,n=8)
def dome(c,z=.15,h=.5,r=.475): lathe([(r-.03,0),(r,.0),(r*1.02,h*.26),(r*.95,h*.55),(r*.76,h*.8),(r*.43,h*.96),(0,h)],(0,.03,z),c,n=36)
def ridge(c,z=.15,h=.5,r=.475,w=.055): tube([(0,.03-(r*1.0)*math.cos(a),z+.02+(h-.02)*math.sin(a)**.8) for a in [math.pi*i/24 for i in range(25)]],w,c,n=8)
def disc(z,r,c,w=.05,x=0,y=.05): lathe([(0,0),(r,0),(r+w*.4,w*.5),(r,w),(0,w)],(x,y,z),c,n=34)
def vr():
    soft((.5,.24,.27),(0,-.29,.03),'#fbfcff',p=4); soft((.42,.05,.19),(0,-.405,.03),'#20243a',p=4)
    for x in(-.15,.15):
        for z in(-.03,.09): ball(.02,(x,-.432,z),'#3fd0ff',n=6,glow=4)
    for k in(-1,1): tube(curve([(k*.24,-.24,.04),(k*.4,-.08,.06),(k*.42,.14,.08),(k*.3,.33,.09),(0,.38,.09)]),.036,'#2a2e45',n=8)
def antennae():
    strap('#7fae00',.03,.36,.03)
    for k in(-1,1): tube(curve([(k*.16,.03,.44),(k*.2,.02,.62),(k*.27,-.02,.76)]),.026,'#c8f000',n=8); ball(.075,(k*.28,-.02,.8),'#c8f000',n=16)
def soldier():
    dome('#66713f',.17,.48); lathe([(.47,0),(.55,-.035),(.56,.0),(.48,.05)],(0,.03,.19),'#4b5430',n=36)
    for k in(-1,1): cap((k*.44,.02,.18),(k*.36,-.14,-.2),.02,'#3b4226',n=6)
    lathe([(.485,0),(.5,.02),(.485,.045)],(0,.03,.3),'#3b4226',n=36)
def racer():
    dome('#ffd21f'); ridge('#2f6bff'); lathe([(.478,0),(.497,.02),(.478,.05)],(0,.03,.15),'#d9a90a',n=36)
    soft((.7,.2,.16),(0,-.4,.35),'#1b2036',rot=(30,0,0),p=3.2)
    for k in(-1,1): soft((.12,.36,.44),(k*.41,.02,.03),'#ffd21f',p=2.8,n=18); cyl(.06,.04,(k*.485,-.06,.28),'#2f6bff',(0,90,0),n=16)
def fedora():
    lathe([(.3,0),(.56,.0),(.605,.03),(.605,.055),(.55,.035),(.46,.045)],(0,.02,.2),'#22202b',n=40); lathe([(.47,0),(.455,.3),(.4,.42),(.27,.44),(.1,.37),(0,.36)],(0,.02,.22),'#22202b',n=36); lathe([(.472,0),(.482,.01),(.472,.11),(.46,.12)],(0,.02,.25),'#d9382a',n=36)
def foil():
    bm=bmesh.new(); n=16; V=[]
    prof=[(.53,.2),(.54,.27),(.45,.42),(.33,.58),(.18,.74),(.03,.92)]
    for i,(r,z) in enumerate(prof): V.append([bm.verts.new((r*R.uniform(.92,1.07)*math.cos(2*math.pi*k/n),.02+r*R.uniform(.92,1.07)*math.sin(2*math.pi*k/n),z+R.uniform(-.018,.018))) for k in range(n)])
    for a,b in zip(V,V[1:]):
        for k in range(n): q=(k+1)%n; bm.faces.new((a[k],a[q],b[q])); bm.faces.new((a[k],b[q],b[k]))
    bm.faces.new(V[-1]); bm.faces.new(V[0][::-1]); add(bm,lambda co,p:['#c9d2dc','#e6ecf2','#aeb9c6'][p.index%3],0,False,GM[-1])
def wizard():
    p='#7a45d0'; g='#ffc53a'
    disc(.22,.585,p,.045,y=.02); lathe([(.495,0),(.485,.1)],(0,.02,.26),g,n=30)
    tube([(0,.02,.26),(0,.03,.47),(.01,.06,.62),(.05,.1,.75),(.12,.16,.84),(.2,.19,.87)],.47,p,n=20,taper=lambda t:max(.07,(1-t)**.92)); ball(.05,(.22,.19,.86),g,n=10,glow=1.2)
def beret():
    soft((1.0,.98,.3),(-.06,.02,.38),'#1c1518',rot=(0,-12,0),p=2.2,n=28); cap((-.1,.02,.5),(-.13,.02,.61),.028,'#1c1518',n=8); tube([(.44*math.cos(a),.02+.45*math.sin(a),.25) for a in [2*math.pi*i/28 for i in range(28)]],.035,'#c8261f',n=7,closed=True)
def clapper():
  with at((.19,-.12,0)):
    box((.46,.05,.32),(0,-.06,-.12),'#1c1518',bev=.02); box((.38,.012,.05),(0,-.09,-.1),'#fff6e6',bev=0); box((.24,.012,.05),(-.07,-.09,-.2),'#fff6e6',bev=0)
    with at((-.21,-.06,.07),(0,-16,0)):
        box((.46,.05,.08),(.23,0,0),'#1c1518',bev=.015)
        for k in range(3): box((.07,.056,.084),(.08+k*.14,0,0),'#fff6e6',(0,24,0),bev=0)
def party():
    lathe([(0,0),(.27,0),(.02,.46),(0,.47)],(0,.03,.36),'#ff4f7b',n=30)
    for k,c in enumerate(['#ffd23f','#35c6ff','#7ee05a']): r=.215-k*.062; lathe([(r+.018,0),(r-.012,.05)],(0,.03,.455+k*.105),c,n=30)
    ball(.075,(0,.03,.84),'#ffd23f',n=14,lump=.12)
    tube([(.275*math.cos(q),.03+.275*math.sin(q),.385) for q in [2*math.pi*i/28 for i in range(28)]],.062,'#ffd23f',n=9,closed=True)
def lolly():
  with at((.13,-.13,0)):
    cap((0,-.05,-.22),(0,-.05,.3),.022,'#ffffff',n=8); cyl(.17,.06,(0,-.05,.42),'#ff4f7b',(90,0,0),n=30,bev=.015)
    tube([((.02+.012*t)*math.cos(t),-.09,.42+(.02+.012*t)*math.sin(t)) for t in [i*.45 for i in range(26)]],.016,'#ffffff',n=6)
def pilot():
    dome('#f2efe6'); ridge('#e8432e'); lathe([(.478,0),(.497,.02),(.478,.05)],(0,.03,.15),'#b9b4a8',n=36); soft((.68,.19,.15),(0,-.4,.35),'#ffb02e',rot=(30,0,0),p=3.2)
    for k in(-1,1): soft((.12,.34,.42),(k*.41,.03,.03),'#f2efe6',p=2.8,n=18); cyl(.09,.05,(k*.475,.02,.08),'#e8432e',(0,90,0),n=18)
    tube(curve([(-.47,-.03,-.06),(-.42,-.24,-.17),(-.22,-.38,-.19)]),.018,'#2a2e45',n=6); ball(.035,(-.2,-.39,-.19),'#2a2e45',n=10)
def phones():
    tube([(.39*math.cos(a),.04,.02+.47*math.sin(a)) for a in [math.pi*i/18 for i in range(19)]],.042,'#ffffff',n=8)
    for k in(-1,1): soft((.13,.27,.31),(k*.395,.02,-.01),'#ffffff',p=2.6,n=18); soft((.06,.19,.23),(k*.45,.02,-.01),'#1a73e8',p=2.6,n=16)
def lidar(name):
    dome('#5a8a3e',.17,.44); soft((.72,.5,.05),(0,-.5,.17),'#3d6130',rot=(-9,0,0),p=2.4,n=26); cyl(.06,.12,(0,.03,.64),'#8b93b8',n=12)
    with joint(name+'.spin',(0,.03,.76),[dict(t='spin',ax='z',s=5)]): cyl(.17,.15,(0,.03,.76),'#dfe6ff',n=20); cyl(.175,.06,(0,.03,.84),'#ff5a3c',n=20,glow=3); box((.06,.06,.1),(.16,.03,.78),'#ffffff',bev=0,glow=4)
def cap_():
    dome('#b06bff',.17,.44); soft((.72,.5,.05),(0,-.5,.17),'#ffd23f',rot=(-9,0,0),p=2.4,n=26); ball(.045,(0,.03,.62),'#ffd23f',n=10)
    with at((0,-.462,.3),(-8,0,0)): text('K',.42,(0,0,-.03),'#ffd23f',ext=.02,align='CENTER')
HEAD={'vr-lab':vr,'uf-zoo':antennae,'broken-peaces':soldier,'motomania':racer,'one-in-the-chamber':fedora,'mkultra':foil,'prime-weaver':wizard,'dlreel':beret,'sunshine':party,'rebel-stars':pilot,'amblr':phones,'lidarcaster':lidar,'arcade':cap_}
HAND={'dlreel':clapper,'sunshine':lolly}
def build():
    world('#dfe6f5',.95,'#ffe6c4',2.4)
    for i,(k,f) in enumerate(HEAD.items()):
        o=(i%5*2.2,0,i//5*2.2)
        with node(k,o):
            with at(o,(0,0,30),.86),at((0,-.01,.25)): f(k) if f is lidar else f()
    for i,(k,f) in enumerate(HAND.items()):
        o=(i*2.2,0,6.6)
        with node(k+'.r',o):
            with at(o,(0,0,30),.86),at((.04,-.09,-.43)): f()
