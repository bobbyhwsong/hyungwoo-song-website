"""접근성 장면의 사람과 동물이 저마다의 방식으로 인사하는 낱장을 만든다.
usage: python friends.py out_dir WIDTH SAMPLES part/parts [이름 ...]   (이름을 주면 그 친구만)"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'clay-portrait'))
from lib3d import *

WHO = {}
def who(name, p, *a, **k):
    b = person(p, *a, **k); WHO[name] = (b, p, a, k); return b

# ---------- the scene ----------
slab(3.15,1.85,mat('#b7c6a6',.95,.2,18),mat('#e9e1d8',.85))
flat(lambda Q:np.linalg.norm((Q-arr(0,-.35))/arr(1.9,1.0),axis=-1)*1.0-1.0,(-2.1,-1.5),(2.1,.8),0,mat('#f0e4d2',.9))
flat(lambda Q:np.abs(Q[...,0]+.2*(Q[...,1]+1.2))-.36+0*Q[...,1],(-1,-1.8),(1,-1.15),0.001,mat('#f0e4d2',.9))
# one tree, many kinds of leaves
tr=empty((.05,1.0,0)); tr.scale=(.98,.98,.88); bark=mat('#a67a54',.8,0,14)
solid(lambda P:su(.12,cone(P,(0,0,0),(0,0,1.25),.15,.10),cone(P,(0,0,.0),(-.25,-.1,-.02),.09,.03),cone(P,(0,0,.0),(.27,-.06,-.02),.09,.03),cone(P,(0,0,.95),(-.6,-.05,1.55),.07,.04),cone(P,(0,0,1.0),(.62,-.05,1.6),.07,.04)),(-.8,-.4,.0),(.8,.4,1.8),bark,tr,.012)
for (x,y,z,q),c in zip(((-.85,0,1.78,.36),(-.42,.12,2.12,.40),(.08,-.05,1.98,.42),(.5,.12,2.2,.37),(.92,0,1.80,.36),(.05,.25,2.28,.30)),('#7fa07a','#a9b878','#6f9a8a','#d9b36c','#8dab7f','#d99a83')):
    k=np.random.default_rng(int(x*100)+200); cs=[(arr(x,y,z)+(k.random(3)-.5)*q*1.1,q*(.62+.2*k.random())) for _ in range(6)]
    solid(lambda P:su(.05,*[np.linalg.norm(P-a,axis=-1)-b for a,b in cs]),(x-1.4*q-.05,y-1.4*q-.05,z-1.4*q-.05),(x+1.4*q+.05,y+1.4*q+.05,z+1.4*q+.05),mat(c,.9,.3,25),tr,.016)
# speech bubbles, turned to the viewer
bubble=lambda x,y,z,side: talk_bubble(x,y,z,side,8)
F=-.036
def dot(e,x,z,r,m): cyl((x,-.02,z),(x,F-.012,z),r,m,e)
red=mat(BURG,.6); ink=mat('#37424f',.6); teal=mat('#4f8088',.6)
BARS=[]
def b_wave(e):
    for i,h in enumerate((.05,.11,.18,.08,.15,.10,.04)): BARS.append(cyl((-.135+i*.045,F,-h/2),(-.135+i*.045,F,h/2),.012,red,e))
def b_braille(e):   # 점자 'hi' (h=1-2-5, i=2-4)
    for ox,on in((-.095,{1,2,5}),(.06,{2,4})):
        for n in range(1,7):
            x=ox+(0 if n<4 else .065); z=.065-((n-1)%3)*.065
            dot(e,x,z,.022 if n in on else .008,ink)
def b_sign(e):      # 'I love you' 손 모양
    sk=mat('#c98f68',.6); C=lambda a,b,r:(lambda P:cone(P,arr(a[0],F-.012,a[1]),arr(b[0],F-.012,b[1]),r,r*.92))
    ps=[C((-.03,-.05),(.03,-.05),.045),C((-.03,-.01),(.035,-.01),.04),C((-.05,.0),(-.062,.105),.018),C((.05,.0),(.068,.09),.016),C((-.055,-.045),(-.125,.0),.018),C((-.015,.0),(-.013,.028),.019),C((.02,.0),(.02,.024),.019),C((0,-.07),(0,-.115),.035)]
    solid(lambda P:su(.008,*[p(P) for p in ps]),(-.17,-.12,-.16),(.12,.03,.14),sk,e,.004)
def b_smile(e):
    cyl((0,-.02,0),(0,F-.006,0),.095,mat('#eec45e',.6),e)
    for s in(-1,1): dot(e,s*.034,.025,.012,ink)
    tube([(-.048,F-.012,-.022),(0,F-.012,-.055),(.048,F-.012,-.022)],.008,ink,e)
# 1. wheelchair user, talking
wc=empty((-1.72,-.38,0),math.radians(4)); fr=mat('#4b5259',.35); ty=mat('#2f3338',.7); cu=mat('#4f8088',.7,.2)
who('wheel',wc,'#d9a441','#4f6472','#8d5a3c','#1f1a19','#f2ece6',pelvis=.60,style='curly',legs=(((.40,-.10,.58),(.46,-.10,.20)),((.40,.10,.58),(.46,.10,.20))),hands=(((.13,-.25,.20),(.34,-.24,.33)),((.10,.26,.18),(.27,.18,.10))),head=(0,-.08,0))
box((.03,0,.475),(.44,.40,.06),cu,wc,.025); box((-.215,0,.74),(.045,.38,.42),cu,wc,.02,(0,-.1,0))
for s in(-1,1):
    for R,r,y,m in((.30,.022,.255,ty),(.255,.008,.285,mat('#c9ced1',.3))):
        bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=64,location=(-.05,s*y,.322),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(m); o.data.shade_smooth(); o.parent=wc
    for i in range(12): a=i*math.pi/6; cyl((-.05,s*.255,.322),(-.05+.29*math.cos(a),s*.255,.322+.29*math.sin(a)),.004,mat('#c9ced1',.3),wc)
    cyl((-.05,s*.20,.322),(-.05,s*.29,.322),.03,fr,wc)
    tube([(-.25,s*.21,.98),(-.21,s*.21,.8),(-.20,s*.21,.47)],.014,fr,wc); cyl((-.25,s*.21,.98),(-.35,s*.21,.98),.018,ty,wc)
    tube([(-.2,s*.21,.46),(.24,s*.21,.46),(.33,s*.17,.36),(.40,s*.13,.09)],.014,fr,wc)
    cyl((.27,s*.215,.07),(.27,s*.185,.07),.07,ty,wc); cyl((.25,s*.20,.08),(.23,s*.20,.45),.012,fr,wc); box((.47,s*.10,.07),(.17,.13,.018),fr,wc,.006)
# 2. signing with both hands
who('signer',empty((-.80,.22,0),math.radians(-52)),'#6f9a8a','#3e3b46','#f0c9a8','#7a4a2c','#8c5f45',style='long',hands=(((.12,-.25,.19),(.27,-.12,.42)),((.12,.25,.17),(.30,.13,.27))),head=(0,.0,-.1))
# 3. blind person with a cane and a guide dog
who('cane',empty((1.0,.12,0),math.radians(205)),'#5f7f9a','#cdb99a','#e8bb9b','#b9b3ad','#5a4437',glasses=True,style='bun',hands=(((.10,-.25,.18),(.28,-.24,.12)),((.10,.25,.19),(.31,.20,.13))),head=(0,-.05,.05))
cyl((.56,.02,.98),(.32,-.42,.03),.012,mat('#fdfbf7',.4),None); cyl((.352,-.36,.16),(.32,-.42,.03),.0135,red,None); cyl((.60,.09,1.12),(.565,.03,.99),.018,ty,None)
def quad(p,m,m2,s=1,sit=False,ears='flop',tail='up',wag=0,up=0,shut=0,bodyl=.5,legl=.3,snout=.10,so=.08,hr=(.105,.09,.09)):
    e=empty((0,0,0),0,p); e.scale=(s,)*3; H=legl
    fr_=arr(bodyl/2,0,H+(.10 if sit else .05)); bk=arr(-bodyl/2+(.12 if sit else 0),0,.13 if sit else H+.05); hd=fr_+arr(.13,0,.24)
    def f(P):
        d=[cone(P,bk,fr_,.115 if sit else .10,.115),cone(P,fr_,hd,.085,.075),ell(P,hd+arr(.02,0,.02),hr),cone(P,hd+arr(so,0,0),hd+arr(so+snout,0,-.02),.05,.036)]
        for y in(-.065,.065):
            d+= [cone(P,fr_+arr(-.02,y,-.02),(fr_[0],y,.04),.045,.032),cone(P,(fr_[0],y,.03),(fr_[0]+.05,y,.028),.032,.03)]
            d+= [ell(P,bk+arr(.02,y*1.4,-.01),(.13,.06,.11)),cone(P,(bk[0]+.05,y*1.5,.03),(bk[0]+.19,y*1.5,.028),.034,.03)] if sit else [cone(P,bk+arr(0,y,-.02),(bk[0]-.02,y,.04),.05,.032),cone(P,(bk[0]-.02,y,.03),(bk[0]+.03,y,.028),.032,.03)]
        if up:     # from lying at the side to upright with a hooked tip
            T=[arr(-.08,0,0),*[arr(*a)*(1-up)+arr(*b)*up for a,b in (((-.11,.045,.035),(-.155,0,.13)),((-.14,.085,.065),(-.165,0,.27)),((-.17,.12,.09),(-.165,0,.40)),((-.185,.14,.105),(-.165,-.035,.485)),((-.2,.16,.12),(-.165,-.10,.475)))]]
            d.append(np.minimum.reduce([cone(P,bk+a,bk+b,.030-.0012*i,.0288-.0012*i) for i,(a,b) in enumerate(zip(T[:-1],T[1:]))]))
        else: d.append(cone(P,bk+arr(-.08,0,0),bk+(arr(-.25*math.cos(wag),.25*math.sin(wag),.14) if tail=='up' else arr(-.2,.16,.12)),.030,.024))
        return su(.035,*d)
    solid(f,(-bodyl/2-.45,-.3,-.005),(bodyl/2+.45,.3,H+.62),m,e,.008)
    for y in(-1,1):
        if ears=='flop': solid(lambda P:cone(P,hd+arr(-.01,y*.075,.07),hd+arr(-.02,y*.115,-.04),.035,.032,(1,.6,1)),hd-.2,hd+.2,m2,e,.005)
        elif ears=='tri': solid(lambda P:cone(P,hd+arr(.0,y*.07,.08),hd+arr(-.005,y*.09,.17),.042,.008),hd-.2,hd+.2,m2,e,.005)
        else: solid(lambda P:cone(P,hd+arr(-.03,y*.035,.07),hd+arr(-.08,y*.06,.27),.028,.026,(.7,1,1)),hd-.3,hd+.32,m2,e,.005)
        if shut==1: tube([hd+arr(hr[0]+.008,y*.066,.036),hd+arr(hr[0]+.016,y*.045,.026),hd+arr(hr[0]+.02,y*.024,.036)],.0055,mat('#231d1c',.4),e); continue
        solid(lambda P:np.linalg.norm((P-hd-arr(hr[0]+.012,y*.042,.04))/arr(1,1,1-.75*shut),axis=-1)*(1-.75*shut)-.0125*(1-.75*shut),hd+arr(.07,y*.042-.03,.01),hd+arr(.16,y*.042+.03,.07),mat('#231d1c',.2),e,.004)
    solid(lambda P:np.linalg.norm(P-hd-arr(so+.032+snout,0,-.008),axis=-1)-.02,hd+arr(so-.01+snout,-.04,-.05),hd+arr(so+.07+snout,.04,.04),mat('#3a2e2b' if ears!='long' else '#c98a85',.4),e,.004)
    return e,hd
dg=empty((1.50,-.55,0),math.radians(196)); dog=lambda **k: quad(dg,mat('#e3bf86',.9,.3,40),mat('#c99a5c',.9,.3),1.0,sit=True,**k)[0]; DOG=[dog()]
hn=red
for x in(.13,): 
    bpy.ops.mesh.primitive_torus_add(major_radius=.125,minor_radius=.014,location=(x,0,.33),rotation=(0,math.radians(62),0)); o=bpy.context.object; o.data.materials.append(hn); o.data.shade_smooth(); o.parent=dg
tube([(.08,-.11,.40),(-.10,-.09,.66),(-.10,.09,.66),(.08,.11,.40)],.011,hn,dg)
# 4. child with a running blade, holding a hand out to the cat
ch=empty((.42,-.92,0),math.radians(172)); ch.scale=(.70,)*3
who('child',ch,'#d98873','#4f6472','#5c3a28','#1f1a19','#f2ece6',shorts=True,blade=1,style='bun',hands=(((.13,-.23,.17),(.36,-.20,.20)),((.02,.25,.17),(.10,.25,-.05))),head=(0,.14,0))
ct=empty((-.55,-1.02,0),math.radians(-8)); cat=lambda **k: quad(ct,mat('#8b8f96',.9,.3,40),mat('#7a7e86',.9,.3),.72,sit=True,ears='tri',tail='side',bodyl=.40,legl=.20,snout=.02,so=.055,hr=(.115,.12,.105),**k)[0]; CAT=[cat()]
# 5. older, broader person with a hearing aid, a bird on the hand
p5=who('elder',empty((2.15,.42,0),math.radians(208)),BURG,'#6b5a4c','#d9a981','#e6e2dc','#3b3a3d',wide=1.28,hands=(((.08,-.33,.18),(.10,-.32,-.03)),((.16,.31,.24),(.36,.24,.40))),head=(0,-.05,.12))
WINGS={}
def bird(p,c,c2,s=1):
    e=empty((0,0,0),0,p); e.scale=(s,)*3
    solid(lambda P:su(.03,ell(P,(0,0,.08),(.09,.055,.06)),ell(P,(.065,0,.145),(.045,.042,.042)),cone(P,(-.07,0,.08),(-.18,0,.06),.03,.016,(1,1,.5))),(-.24,-.1,-.01),(.15,.1,.22),mat(c,.8,.2),e,.005)
    WINGS[p.name]=[]
    for y in(-1,1):
        w=empty((-.02,y*.045,.115),0,e); WINGS[p.name].append((y,w))
        solid(lambda P:ell(P,(0,y*.005,-.03),(.075,.018,.04)),(-.1,-.05,-.1),(.1,.05,.05),mat(c2,.8,.2),w,.005)
        solid(lambda P:np.linalg.norm(P-arr(.09,y*.034,.155),axis=-1)-.008,(.07,y*.034-.02,.13),(.11,y*.034+.02,.18),mat('#231d1c',.2),e,.003); cyl((0,y*.02,.03),(.01,y*.02,-.01),.005,mat('#c98a5e',.6),e)
    cyl((.10,0,.143),(.145,0,.135),.014,mat('#e0a040',.5),e,.002)
hb=empty((.40,.24,.425),math.radians(165),p5); bird(hb,'#7fb0c4','#4f8aa3',1.1)
yb=empty((-1.42,-1.18,0),math.radians(25)); bird(yb,'#e6c07a','#c98a5e',1.0)
rb=empty((-2.35,-.95,0),math.radians(20)); quad(rb,mat('#f3ebe1',.95,.4,40),mat('#e8d3c8',.95,.3),.58,sit=True,ears='long',tail='side',bodyl=.34,legl=.14,snout=.02,so=.06,hr=(.11,.095,.095))
# bubbles
BUB=dict(wheel=bubble(-1.36,-.38,1.72,-1),signer=bubble(-.42,.10,1.88,-1),cane=bubble(.60,.02,1.86,1),elder=bubble(1.62,.36,1.95,1))
b_wave(BUB['wheel']); b_sign(BUB['signer']); b_braille(BUB['cane']); b_smile(BUB['elder'])
for x,y,c in((-2.7,-.2,'#e9b7a8'),(-2.5,.45,'#f6efe4'),(-2.0,.95,'#e8c878'),(-1.5,1.15,'#e9b7a8'),(2.75,-.25,'#e8c878'),(2.45,-.75,'#e9b7a8'),(2.2,-1.0,'#f6efe4'),(1.6,1.2,'#f6efe4'),(1.3,-1.4,'#e8c878'),(-1.0,-1.5,'#f6efe4')): flower(x,y,c,1.5)

# ---------- greetings ----------
ease = lambda t: t * t * (3 - 2 * t)
mix = lambda a, b, t: tuple(arr(*a) * (1 - t) + arr(*b) * t)

def arms(name, hands, fists=(0, 0)):
    b, p, a, k = WHO[name]
    person(p, *a, **{**k, 'hands': hands, 'fists': fists}, into=b)
def bend(s, hand, pole=None):
    """elbow for a hand position, with both arm segments at a fixed length"""
    A, H = arr(.035, s * .175, .41), arr(*hand); u, f = .265, .29; d = H - A; L = np.linalg.norm(d)
    if L > .99 * (u + f): H = A + d * .99 * (u + f) / L; d = H - A; L = np.linalg.norm(d)
    d /= L; x = (u * u - f * f + L * L) / (2 * L); v = arr(*(pole or (-.2, s * .6, -1))); v -= d * (v @ d); v /= np.linalg.norm(v)
    return tuple(A + d * x + v * math.sqrt(max(u * u - x * x, 0))), tuple(H)
def pulse(name, t): BUB[name].scale = (1 + .16 * t,) * 3
def swing(name, i, up, phase):
    """raise hand i beside the head and wave"""
    rest = list(WHO[name][3]['hands']); s = (-1, 1)[i]
    el = (.24, s * .27, .36); a = .44 + .34 * math.sin(phase); h = (el[0] + .29 * math.sin(a), s * .29, el[2] + .29 * math.cos(a))
    rest[i] = (mix(rest[i][0], el, up), mix(rest[i][1], h, up)); arms(name, tuple(rest))
UP = [ease(t) for t in (.18, .42, .68, .88, 1)]
RING = [i * math.pi / 4 for i in range(1, 9)]          # one wave, ends where it began
WAVE = [(u, 0) for u in UP] + [(1, p) for p in RING]

def wheel(f):
    u, p = f; swing('wheel', 0, u, p); pulse('wheel', u)
    for i, o in enumerate(BARS): o.scale = (1, 1, 1 + u * .55 * math.sin(p * 2 + i * 1.7) if p else 1)
def cane(f): u, p = f; swing('cane', 1, u, p); pulse('cane', u)
def child(f):
    u, p = f; swing('child', 1, u, p); ch.location.z = .11 * abs(math.sin(p))
def elder(f):
    b = WHO['elder'][0]; b.rotation_euler.y = f * .40; HEADS[b.name].rotation_euler.y = .12 + f * .22; pulse('elder', f)
    for y, w in WINGS[hb.name]: w.rotation_euler.x = y * f * 1.5
# "안녕하세요" in Korean Sign Language: the right palm strokes down the left arm, then both fists go down in front of the chest
R0, L0 = ((.12, -.25, .19), (.27, -.12, .42)), ((.12, .25, .17), (.30, .13, .27))
LEFT = bend(1, (.34, .10, .22), (-.1, .7, -1))
def stroke(t): return bend(-1, mix((.13, .19, .31), (.36, .05, .30), t), (.1, -1, -.7))
def fists_at(t): return tuple(bend(s, (.30, s * .115, .37 - .15 * t), (-.1, s * .9, -.8)) for s in (-1, 1))
pair = lambda A, B, t: tuple((mix(a[0], b[0], t), mix(a[1], b[1], t)) for a, b in zip(A, B))
KSL = ([('to', t) for t in (.2, .5, .8, 1)] + [('stroke', t) for t in (.12, .28, .45, .62, .78, .9, 1)] + [('lift', t) for t in (.3, .7, 1)]
       + [('down', t) for t in (.25, .6, .88, 1)] + [('back', t) for t in (.2, .5, .8)])
def signer(f):
    k, t = f; e = ease(t); lead = (stroke(0), LEFT); end = (stroke(1), LEFT)
    if k == 'to': h, fi = pair((R0, L0), lead, e), (0, t > .4)
    elif k == 'stroke': h, fi = (stroke(t), LEFT), (0, 1)
    elif k == 'lift': h, fi = pair(end, fists_at(0), e), (t > .5, 1)
    elif k == 'down': h, fi = fists_at(t), (1, 1)
    else: h, fi = pair(fists_at(1), (R0, L0), e), (t < .4,) * 2
    arms('signer', h, fi); pulse('signer', {'to': e, 'back': 1 - e}.get(k, 1))
def redo(L, make):
    for o in [L[0], *L[0].children_recursive]: bpy.data.objects.remove(o)
    L[0] = make()
def dog_(p): redo(DOG, lambda: dog(wag=.75 * math.sin(p)))
def cat_(f):   # what cats do when they like someone: turn to them with the tail upright, then blink slowly
    u, shut = f; ct.rotation_euler.z = math.radians(-8 - 50 * u); redo(CAT, lambda: cat(up=u, shut=shut))
def rabbit(t): rb.location.z = .30 * math.sin(math.pi * t); rb.rotation_euler.y = -.26 * math.sin(2 * math.pi * t)
def bird_(p):
    yb.location.z = .13 * abs(math.sin(p / 2))
    for y, w in WINGS[yb.name]: w.rotation_euler.x = y * (.95 - .95 * math.cos(p * 2))

# name: (pose function, frames, crop box in a 1400 px wide picture)
ACTS = dict(
    wheel=(wheel, WAVE, (250, 240, 520, 640)), signer=(signer, KSL, (480, 185, 700, 600)), cane=(cane, WAVE, (765, 205, 975, 625)),
    child=(child, WAVE, (655, 400, 850, 720)), elder=(elder, [ease(i / 8) for i in range(1, 9)], (930, 170, 1240, 620)),
    dog=(dog_, RING, (850, 500, 1130, 700)), cat=(cat_, [(ease(i / 6), 0) for i in range(1, 7)] + [(1, .45), (1, .85), (1, 1)], (490, 520, 690, 712)),
    rabbit=(rabbit, [i / 9 for i in range(1, 10)], (140, 470, 290, 675)), bird=(bird_, RING, (310, 590, 430, 710)))

if __name__ == '__main__':
    out, W, S = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); part, parts = map(int, sys.argv[4].split('/')); names = sys.argv[5:]
    os.makedirs(out, exist_ok=True); stage(W, S, 8, tz=.94)
    R = sc.render; R.use_persistent_data = True; sc.cycles.seed = 1; H = round(W * .6); n = 0
    if part == 0: json.dump({k: dict(frames=k, at=v[2][:2], box=v[2]) for k, v in ACTS.items()}, open(f'{out}/boxes.json', 'w'))
    def shot(path):
        R.filepath = path; bpy.ops.render.render(write_still=True)
    if part == 0 and (not names or 'base' in names): shot(f'{out}/base.png')
    R.use_border = R.use_crop_to_border = True
    for name, (pose, frames, (x0, y0, x1, y1)) in ACTS.items():
        if names and name not in names: continue
        R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = x0 / 1400, x1 / 1400, 1 - y1 / 840, 1 - y0 / 840
        mine = [(i, f) for i, f in enumerate(frames, 1)]
        if n % parts == part or parts == 1:
            for i, f in mine: pose(f); shot(f'{out}/{name}-{i:02}.png')
        n += 1
