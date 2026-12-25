from props import *

def build():
    world('#cfe4ff',.7,'#fff0d8',3.0)
    room('#7ab8ff','#f2e6cc',side='#68a6ee',name='NAME',sign='#1d3f8a')
    box((1.6,1.6,.5),(0,0,.27),'#ffffff',bev=.05)
    with node('star',(0,0,1.5),move=[dict(t='bob',a=.1,s=1.5),dict(t='spin',ax='z',s=.8)],poke='jump'):
        ball(.6,(0,0,1.5),'#ff4f7b',lump=.15)
    lamp('AREA',(0,-1,3.55),130,'#fff4e0',5)
