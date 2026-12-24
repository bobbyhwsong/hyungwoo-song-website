"""갈림길 장면: 누른 쪽 길을 반투명한 '나'가 먼저 걸어가고, 그동안 사람과 로봇이 이야기하는 낱장을 만든다.
usage: python paths.py out_dir WIDTH SAMPLES part/parts [left|right|base ...] [--every N]"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'clay-portrait'))
from lib3d import *

# ---------- the scene ----------
GR=mat('#b7c6a6',.95,.2,18); slab(3.15,1.85,GR,mat('#e9e1d8',.85))
PATH=mat('#f0e4d2',.9)
L=bez((-.05,-1.0),(-.1,.1),(-1.95,.35)); R=bez((-.05,-1.0),(-.0,.1),(1.75,.25))
flat(lambda Q:su(.12,poly(Q,[(-.05,-1.83),(-.05,-1.0)])-.27,poly(Q,L)-.25,poly(Q,R)-.25),(-2.4,-1.79),(2.2,.9),0,PATH)
# stepping dots on both ways
for B in(L,R):
    for i in range(5,15,2):
        x,y=B[i]; cyl((x,y,.01),(x,y,.02),.035,mat('#d8a9a4',.8))
# signpost
W1=mat('#b98457',.55); W2=mat('#c99c70',.55); sg=empty((.17,.62,0))
cyl((0,0,0),(0,0,1.72),.04,W1,sg); solid(lambda P:np.linalg.norm(P-arr(0,0,1.75),axis=-1)-.06,(-.1,-.1,1.65),(.1,.1,1.85),W1,sg)
def board(z,dr,tilt):
    v=[(-.18,0,-.12),(.52,0,-.12),(.68,0,0),(.52,0,.12),(-.18,0,.12)]; v=[(x*dr,y,zz) for x,y,zz in v]
    me=bpy.data.meshes.new('b'); n=5; vv=[(x,-.025,q) for x,_,q in v]+[(x,.025,q) for x,_,q in v]
    f=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    me.from_pydata(vv,[],f); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=add(me,W2,sg,False); o.location=(0,-.055,z); o.rotation_euler=(0,tilt,0); b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=3
    return o
def ico(o,parts,m):
    for a,b in parts: tube([(a[0],-.03,a[1]),((a[0]+b[0])/2,-.03,(a[1]+b[1])/2),(b[0],-.03,b[1])],.011,m,o)
wm=mat('#fbf6ee',.6)
b1=board(1.50,-1,.05); ico(b1,[((-.33,.0),(-.25,.07)),((-.25,.07),(-.17,.0)),((-.31,.01),(-.31,-.07)),((-.19,.01),(-.19,-.07)),((-.31,-.07),(-.19,-.07))],wm)
b2=board(1.18,1,.05); ico(b2,[((.16,-.05),(.36,-.05)),((.16,-.05),(.12,-.015)),((.36,-.05),(.40,-.015)),((.12,-.015),(.40,-.015)),((.25,-.01),(.25,.08)),((.25,.08),(.34,.01))],wm)
# choice A: a house with a garden
hs=empty((-2.2,.88,0),.28)
box((0,0,.36),(.95,.72,.72),mat('#f4ece1',.85),hs,.015)
def roof():
    v=[(-.57,-.47,.68),(.57,-.47,.68),(.57,.47,.68),(-.57,.47,.68),(-.57,0,1.14),(.57,0,1.14)]
    me=bpy.data.meshes.new('r'); me.from_pydata(v,[],[(3,2,1,0),(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)]); o=add(me,mat('#c98a5e',.8),hs,False); b=o.modifiers.new('b','BEVEL'); b.width=.025; b.segments=3
roof(); box((.3,.12,1.08),(.13,.13,.36),mat('#e2d3c2',.85),hs)
box((-.18,-.365,.25),(.22,.03,.46),W1,hs,.01); solid(lambda P:np.linalg.norm(P-arr(-.10,-.39,.25),axis=-1)-.014,(-.13,-.42,.22),(-.07,-.36,.28),mat('#e6c66f',.3),hs,.004)
box((.22,-.365,.40),(.26,.03,.24),wm,hs,.01); 
for dx in(-.055,.055): box((.22+dx,-.382,.40),(.09,.01,.19),mat('#ffe3a3',.4,0,0,.5),hs,.003)
tree(-2.75,.35,.62,'#7fa07a',1); tree(-.85,1.45,.72,'#8dab7f',2)
for x,y,c in((-2.1,-.12,'#e9b7a8'),(-2.35,-.02,'#f6efe4'),(-2.55,-.2,'#e8c878'),(-1.55,.75,'#f6efe4')): flower(x,y,c,1.5)
# choice B: a lake with a sailing boat
lk=lambda Q:np.linalg.norm((Q-arr(2.0,.93))/arr(1.0,.66),axis=-1)*.66-.66
flat(lambda Q:lk(Q)-.07,(.8,.1),(3.15,1.75),.005,mat('#efdfc2',.95)); flat(lk,(.9,.1),(3.1,1.7),.012,mat('#8fbcc6',.15))
for i in range(5): box((1.72+.02*i,.20+.115*i,.05),(.36,.10,.03),W2,None,.008,(0,0,-.15))
bt=empty((2.28,1.02,.02),-.12)
solid(lambda P:np.maximum(np.maximum(ell(P,(0,0,.16),(.48,.19,.19)),P[...,2]-.17),-ell(P,(0,0,.19),(.42,.145,.12))),(-.55,-.25,-.06),(.55,.25,.22),mat('#c08a5c',.5),bt)
cyl((.03,0,.05),(.03,0,1.25),.016,W1,bt)
def sail(p,m):
    me=bpy.data.meshes.new('s'); N=10; v=[];f=[];a,b,c=map(lambda q:arr(*q),p)
    for i in range(N+1):
        for j in range(N+1): u=i/N; w=j/N*(1-u); q=a*(1-u-w)+b*w+c*u; v.append(q+arr(0,-.12*math.sin(math.pi*min(1,w/(1-u+1e-6)))*(1-u),0))
    for i in range(N):
        for j in range(N): k=i*(N+1)+j; f.append((k,k+1,k+N+2,k+N+1))
    me.from_pydata(v,[],f); o=add(me,m,bt); o.modifiers.new('s','SOLIDIFY').thickness=.008
sail(((-.02,0,.30),(-.45,0,.30),(.01,0,1.2)),wm); sail(((.07,0,.28),(.42,0,.26),(.05,0,1.08)),mat('#e9c58b',.8))
tree(1.02,1.42,.7,'#7fa07a',5)
for x,y,c in((2.75,-.1,'#e8c878'),(2.45,-.25,'#f6efe4'),(1.0,.85,'#e9b7a8')): flower(x,y,c,1.5)
# the person deciding
U=dict(top=BURG,pants='#37424f',skin='#e8bb9b',hair='#2b2221',shoe='#f2ece6',style='bob')
u=empty((-.42,-1.0,0),math.radians(-14))
ME=dict(**U,hands=(((.13,-.24,.20),(.17,-.07,.45)),((.09,.25,.17),(.22,.03,.15))),head=(0,-.06,.18),legs=(((.03,-.09,.46),(0,-.1,.12)),((.05,.09,.46),(.05,.11,.12)))); me=person(u,**ME)
# the same person, tried out on each path (translucent)
def ghost():
    m=bpy.data.materials.new('ghost'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin('#d98f8c'); b.inputs['Roughness'].default_value=.6
    b.inputs['Emission Color'].default_value=lin('#e9aaa6'); b.inputs['Emission Strength'].default_value=.25
    g=nt.nodes.new('ShaderNodeNewGeometry'); lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35
    r=nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.42; r.inputs['To Max'].default_value=.85; nt.links.new(lw.outputs['Facing'],r.inputs['Value']); m['range']=r.name
    inv=nt.nodes.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; nt.links.new(g.outputs['Backfacing'],inv.inputs[1])
    mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(r.outputs[0],mu.inputs[0]); nt.links.new(inv.outputs[0],mu.inputs[1]); 
    # only the first surface the eye meets is drawn, so joints and overlaps inside the body stay hidden
    lp=nt.nodes.new('ShaderNodeLightPath'); lt=nt.nodes.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.inputs[1].default_value=.5; nt.links.new(lp.outputs['Transparent Depth'],lt.inputs[0])
    m2=nt.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY'; nt.links.new(mu.outputs[0],m2.inputs[0]); nt.links.new(lt.outputs[0],m2.inputs[1]); nt.links.new(m2.outputs[0],b.inputs['Alpha']); return m
G=ghost(); walk=dict(legs=(((.14,-.09,.47),(.20,-.095,.13)),((-.03,.09,.46),(-.24,.095,.19))),hands=(((-.12,-.24,.19),(-.10,-.24,-.05)),((.10,.24,.18),(.27,.20,.03))))
HOLO={}
def holo(key,p,rz,k=None,M=None):
    e=empty((*p,0),rz); person(e,**{**U,**(k or walk)},M=M or G); HOLO[key]=e
REST=dict(left=((-1.35,.17),math.radians(172)),right=((1.18,.08),math.radians(4)))
for k,(p,rz) in REST.items(): holo(k,p,rz)
# the AI: small, lower than the person, opens both arms to both paths
rb=empty((.62,-1.12,0),math.radians(228)); wh=mat('#fbf8f4',.35); dk=mat('#2f3a44',.2); sb=mat('#86a3ad',.45)
solid(lambda P:cone(P,(0,0,.20),(0,0,.40),.17,.145),(-.25,-.25,0),(.25,.25,.6),wh,rb); solid(lambda P:ell(P,(0,0,.045),(.12,.12,.045)),(-.2,-.2,-.01),(.2,.2,.1),sb,rb)
solid(lambda P:ell(P,(0,0,.70),(.185,.215,.16)),(-.3,-.3,.5),(.3,.3,.9),wh,rb)
solid(lambda P:np.maximum(ell(P,(.03,0,.70),(.168,.175,.115)),.08-P[...,0]),(.05,-.25,.5),(.3,.25,.9),dk,rb,.005)
ey=mat('#c9f0ee',.3,0,0,1.5); ARM={}
for s in(-1,1):
    solid(lambda P:ell(P,(.183,s*.065,.72),(.012,.02,.028)),(.15,s*.065-.04,.67),(.21,s*.065+.04,.77),ey,rb,.004)
    solid(lambda P:cone(P,(0,s*.15,.40),(.05,s*.36,.50),.04,.045),(-.1,min(0,s*.5),.25),(.2,max(0,s*.5),.65),sb,ARM.setdefault(s,empty((0,0,0),0,rb)))
tube([(.187,-.03,.665),(.193,0,.657),(.187,.03,.665)],.006,ey,rb)
cyl((0,0,.85),(0,0,.95),.01,sb,rb); solid(lambda P:np.linalg.norm(P-arr(0,0,.97),axis=-1)-.032,(-.05,-.05,.92),(.05,.05,1.02),mat('#e8c878',.4,0,0,.6),rb,.005)
for x,y,c in((-1.6,-1.0,'#f6efe4'),(-1.35,-1.25,'#e8c878'),(1.7,-1.05,'#e9b7a8'),(1.95,-.9,'#f6efe4'),(-2.4,-.9,'#e9b7a8')): flower(x,y,c,1.5)

# ---------- speech ----------
AZ = -8; RED = mat(BURG, .6)
def say(x, y, z, side, parts):
    e = talk_bubble(x, y, z, side, AZ)
    for pts in parts: tube([(a, -.042, b) for a, b in pts], .013, RED, e)
    e.scale = (0,) * 3; return e
ASK = say(-.86, -1.0, 1.62, 1, [[(-.05, .045), (-.035, .078), (0, .09), (.037, .075), (.045, .04), (.015, .005), (.0, -.03)], [(-.002, -.075), (.002, -.077)]])
line = lambda a, b: [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b]
HOME = say(1.42, -1.25, .52, -1, [line((-.10, .0), (0, .085)), line((0, .085), (.10, .0)), line((-.075, .015), (-.075, -.08)), line((.075, .015), (.075, -.08)), line((-.075, -.08), (.075, -.08))])
BOAT = say(1.42, -1.25, .52, -1, [line((-.07, -.075), (.07, -.075)), line((-.07, -.075), (-.11, -.03)), line((.07, -.075), (.11, -.03)), line((-.11, -.03), (.11, -.03)), line((0, -.02), (0, .095)), line((0, .095), (.08, .01))])

# ---------- walking ----------
STRIDE, N = .88, 28                     # ground covered by two steps; frames in one walk
ease = lambda t: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, t)))
mix = lambda a, b, t: tuple(arr(*a) * (1 - t) + arr(*b) * t)
def gait(ph):
    legs, hands = [], []
    for s, th in ((-1, ph), (1, ph + math.pi)):
        c, n = math.cos(th), math.sin(th); hip = arr(0, 0, .85)
        an = arr(.215 * c, 0, .125 + .065 * max(0, -c) ** 2 + .09 * max(0, -n)); d = an - hip; D = min(np.linalg.norm(d), .748); d /= np.linalg.norm(d)
        x = (.405 ** 2 - .345 ** 2 + D * D) / (2 * D); k = hip + d * x + arr(-d[2], 0, d[0]) * math.sqrt(max(.405 ** 2 - x * x, 0)); an = hip + d * D
        legs.append(((k[0], s * .09, k[2]), (an[0], s * .095, an[2])))
        w = (1 + c) / 2            # the arm swings against the leg on its side
        hands.append((mix((.10, s * .24, .18), (-.12, s * .24, .19), w), mix((.27, s * .20, .03), (-.10, s * .24, -.05), w)))
    return dict(legs=tuple(legs), hands=tuple(hands))
def way(side):
    """points from behind the person to the place where the figure stands in the still picture"""
    B = np.array(bez((-.05, -1.0), *(((-.1, .1), (-1.95, .35)) if side == 'left' else ((-.0, .1), (1.75, .25))), 200)); rest = arr(*REST[side][0])
    e = int(np.argmin(np.linalg.norm(B - rest, axis=1))); B = B[24:e + 1]; B = B + (rest - B[-1]) * np.linspace(0, 1, len(B))[:, None] ** 2
    return B, np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(B, axis=0), axis=1))])
GOAL = dict(left=(-2.12, .34), right=(1.74, .27))
G2, G3 = ghost(), ghost()
def fade(m, k):
    r = m.node_tree.nodes[m['range']]; r.inputs['To Min'].default_value = .42 * k; r.inputs['To Max'].default_value = .85 * k
def drop(key):
    e = HOLO.pop(key, None)
    if e:
        for o in [*e.children_recursive, e]: bpy.data.objects.remove(o)
def pose(side, i):
    """frame i of 1..N; frame N + 1 would be the still picture again"""
    t = i / (N + 1); (rest, rz) = REST[side]; drop(side); drop('next')
    # the figure already on the way walks on to the end and disappears there
    g = arr(*GOAL[side]) - arr(*rest); far = np.linalg.norm(g); gone = min(1, t * 2.35); step = far * gone
    if gone < 1:
        fade(G2, 1 - ease((gone - .6) / .4)); a = math.atan2(g[1], g[0]) % (2 * math.pi)
        holo(side, tuple(arr(*rest) + g * gone), rz + (a - rz) * ease(gone * 2), gait(2 * math.pi * step / STRIDE), G2)
    # another one steps out from behind the person and walks to where the first one stood
    P, S = way(side); s = S[-1] * t; p = [np.interp(s, S, P[:, k]) for k in (0, 1)]; q = [np.interp(min(s + .05, S[-1]), S, P[:, k]) - np.interp(s - .05, S, P[:, k]) for k in (0, 1)]
    h = math.atan2(q[1], q[0]) % (2 * math.pi); h = h + ((rz - h + math.pi) % (2 * math.pi) - math.pi) * ease((t - .75) * 4)
    fade(G3, ease(t * 5)); holo('next', p, h, gait(-2 * math.pi * (S[-1] - s) / STRIDE), G3)
    # meanwhile the person asks and the robot answers
    talk = ease(t * 6) * ease((1 - t) * 6); ask = ease(t * 9) * ease((.50 - t) * 9); ans = ease((t - .36) * 9) * ease((1 - t) * 9)
    A = ME['hands']; w = .035 * math.sin(t * 6 * math.pi)
    person(u, **{**ME, 'hands': ((mix(A[0][0], (.12, -.26, .19), talk), mix(A[0][1], (.33, -.15, .28 + w), talk)), (mix(A[1][0], (.11, .25, .17), talk), mix(A[1][1], (.32, .10, .20 - w), talk)))}, into=me)
    HEADS[me.name].rotation_euler = (0, -.06 + talk * (.10 + .05 * math.sin(t * 8 * math.pi)), .18 - .10 * talk)
    rb.rotation_euler.z = math.radians(228 - 20 * talk); rb.location.z = .02 * talk * abs(math.sin(t * 7 * math.pi))
    arm = -1 if side == 'left' else 1
    for k, e in ARM.items():
        a = k * ans * (.55 + .12 * math.sin(t * 10 * math.pi)) if k == arm else 0        # lift the arm on the chosen side
        e.rotation_euler.x = a; v = arr(0, k * .15, .40); c, n = math.cos(a), math.sin(a); e.location = (0, v[1] - (v[1] * c - v[2] * n), v[2] - (v[1] * n + v[2] * c))
    ASK.scale = (1.35 * ask + 1e-4,) * 3
    for k, e in (('left', HOME), ('right', BOAT)): e.scale = ((1.35 * ans if k == side else 0) + 1e-4,) * 3
def reset(side): drop('next'); drop(side); holo(side, *REST[side])

# crop boxes in a 1400 px wide picture
BOX = dict(left=(215, 150, 1150, 670), right=(470, 150, 1150, 670))

if __name__ == '__main__':
    av = sys.argv[1:]; every = int(av.pop(av.index('--every') + 1)) if '--every' in av else 1; av = [a for a in av if a != '--every']
    out, W, S = av[0], int(av[1]), int(av[2]); part, parts = map(int, av[3].split('/')); names = av[4:] or ['base', 'left', 'right']
    os.makedirs(out, exist_ok=True); stage(W, S, AZ)
    R = sc.render; R.use_persistent_data = True; sc.cycles.seed = 1
    if part == 0: json.dump({k: dict(frames=k, at=b[:2], box=b) for k, b in BOX.items()}, open(f'{out}/boxes.json', 'w'))
    def shot(path): R.filepath = path; bpy.ops.render.render(write_still=True)
    if part == 0 and 'base' in names: shot(f'{out}/base.png')
    R.use_border = R.use_crop_to_border = True
    for side in ('left', 'right'):
        if side not in names: continue
        x0, y0, x1, y1 = BOX[side]; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = x0 / 1400, x1 / 1400, 1 - y1 / 840, 1 - y0 / 840
        for i in range(1, N + 1, every):
            if i % parts == part: pose(side, i); shot(f'{out}/{side}-{i:02}.png')
        reset(side)
