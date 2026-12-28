"""대화형 AI 장면: 역사 수업, 야구 관람, 쇼핑에서 사람과 AI가 이야기한다. 한 쌍을 누르면 둘이 말을 주고받는 낱장을 만든다.
usage: python talk.py out_dir WIDTH SAMPLES part/parts [base|history|game|shop ...] [--every N]"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'clay-portrait'))
from lib3d import *
AZ = -6; rad = math.radians
slab(3.15, 1.85, mat('#b7c6a6', .95, .2, 18), mat('#e9e1d8', .85))
flat(lambda Q: su(.12, *[np.linalg.norm((Q - arr(x, y)) / arr(rx, ry), axis=-1) * ry - ry for x, y, rx, ry in ((-1.85, -.55, 1.0, .72), (0, .35, 1.15, .72), (1.85, -.55, 1.0, .72))]), (-3, -1.5), (3, 1.3), 0, mat('#f0e4d2', .9))

# ---------- the AI: the same robot in three roles ----------
WH, DK, SB = mat('#fbf8f4', .35), mat('#2f3a44', .2), mat('#86a3ad', .45); EY = mat('#c9f0ee', .3, 0, 0, 1.5)
def robot(x, y, face, s, body=None):
    rb = empty((x, y, 0), rad(face)); rb.scale = (s,) * 3; arms = {}
    solid(lambda P: cone(P, (0, 0, .20), (0, 0, .40), .17, .145), (-.25, -.25, 0), (.25, .25, .6), body or WH, rb); solid(lambda P: ell(P, (0, 0, .045), (.12, .12, .045)), (-.2, -.2, -.01), (.2, .2, .1), SB, rb)
    hd = empty((0, 0, 0), 0, rb)
    solid(lambda P: ell(P, (0, 0, .70), (.185, .215, .16)), (-.3, -.3, .5), (.3, .3, .9), WH, hd)
    solid(lambda P: np.maximum(ell(P, (.03, 0, .70), (.168, .175, .115)), .08 - P[..., 0]), (.05, -.25, .5), (.3, .25, .9), DK, hd, .005)
    for k in (-1, 1):
        solid(lambda P: ell(P, (.183, k * .065, .72), (.012, .02, .028)), (.15, k * .065 - .04, .67), (.21, k * .065 + .04, .77), EY, hd, .004)
        solid(lambda P: cone(P, (0, k * .15, .40), (.07, k * .33, .33), .04, .045), (-.1, min(0, k * .5), .15), (.2, max(0, k * .5), .6), SB, arms.setdefault(k, empty((0, 0, 0), 0, rb)))
    tube([(.187, -.03, .665), (.193, 0, .657), (.187, .03, .665)], .006, EY, hd)
    return dict(root=rb, head=hd, arms=arms, face=rad(face))
def lift(r, k, a):
    """raise the arm on side k by a radians around the shoulder"""
    e = r['arms'][k]; a *= k; v = arr(0, k * .15, .40); c, n = math.cos(a), math.sin(a)
    e.rotation_euler.x = a; e.location = (0, v[1] - (v[1] * c - v[2] * n), v[2] - (v[1] * n + v[2] * c))
def bubble(x, y, z, side, parts, s=1.3):
    e = talk_bubble(x, y, z, side, AZ); m = mat(BURG, .6); e.scale = (s,) * 3
    for pts in parts: tube([(a, -.042, b) for a, b in pts], .013, m, e)
    e['s'] = s; return e
line = lambda a, b: [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b]
ring = lambda r, x=0, y=0: [(x + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)]

# ---------- 1. history class: a student and an AI in a top hat ----------
st = empty((-2.40, -.62, 0), rad(-30))
ST = dict(top='#d9a441', pants='#4a5a63', skin='#8a5a3c', hair='#231c1b', shoe='#f2ece6', style='curly', hands=(((.13, -.22, .17), (.29, -.075, .20)), ((.13, .22, .17), (.29, .075, .20))), head=(0, .16, .05))
s_b = person(st, **ST)
bk = empty((.36, 0, .24), 0, s_b); bk.rotation_euler = (0, -.55, 0)
for k in (-1, 1): box((0, k * .115, 0), (.30, .22, .022), mat(BURG, .7), bk, .008, (k * .18, 0, 0)); box((0, k * .112, .02), (.27, .20, .02), mat('#fdfbf7', .8), bk, .006, (k * .18, 0, 0))
hat = robot(-1.42, -.50, 228, 1.25); HT = mat('#39363b', .6)
cyl((0, 0, .835), (0, 0, .860), .205, HT, hat['head']); cyl((0, 0, .85), (0, 0, 1.12), .135, HT, hat['head'], .15); cyl((0, 0, .862), (0, 0, .905), .140, mat(BURG, .6), hat['head'], .143)
solid(lambda P: su(.01, *[ell(P, (.19, k * .035, .69), (.014, .04, .012)) for k in (-1, 1)]), (.15, -.1, .66), (.22, .1, .72), HT, hat['head'], .004)
tube([(.187, -.03, .655), (.193, 0, .647), (.187, .03, .655)], .005, EY, hat['head'])
Q1 = bubble(-2.0, -.62, 1.98, -1, [[(-.05, .045), (-.035, .078), (0, .09), (.037, .075), (.045, .04), (.015, .005), (.0, -.03)], [(-.002, -.075), (.002, -.077)]])
A1 = bubble(-.72, -.75, 1.12, -1, [line((-.11, .06), (.11, .06)), line((-.11, 0), (.11, 0)), line((-.11, -.06), (.03, -.06))])

# ---------- 2. watching baseball together ----------
tv = empty((0, .95, 0), 0)
box((0, 0, 1.12), (1.66, .09, 1.02), mat('#3b444b', .4), tv, .05); box((0, -.05, 1.12), (1.50, .02, .86), mat('#8fb487', .6, 0, 0, .12), tv, .02)
box((0, -.062, 1.42), (1.50, .012, .26), mat('#b9d7de', .6, 0, 0, .2), tv, .004)
dirt = mat('#d8ab7c', .8); FS = mat('#fdfbf7', .6)
box((0, -.064, .98), (.40, .012, .40), dirt, tv, .004, (0, math.pi / 4, 0)); box((0, -.070, .98), (.27, .012, .27), mat('#8fb487', .6, 0, 0, .12), tv, .004, (0, math.pi / 4, 0))
for x, z in ((0, .72), (.26, .98), (0, 1.24), (-.26, .98)): box((x, -.078, z), (.055, .012, .055), FS, tv, .004, (0, math.pi / 4, 0))
BALL = empty((.42, -.10, 1.40), 0, tv); solid(lambda P: np.linalg.norm(P, axis=-1) - .062, (-.08,) * 3, (.08,) * 3, FS, BALL, .005)
for k in (-1, 1): tube([(k * .055, -.025, .035), (k * .028, -.057, 0), (k * .055, -.025, -.035)], .005, mat('#c0453f', .6), BALL)
for k in (-1, 1): cyl((k * .5, 0, 0), (k * .42, 0, .64), .035, mat('#b98457', .55), tv)
fa = empty((-1.02, .42, 0), rad(-62))
UP = (((.07, -.33, .47), (.12, -.30, .76)), ((.07, .33, .47), (.12, .30, .76)))
FA = dict(top=BURG, pants='#37424f', skin='#e8bb9b', hair='#2b2221', shoe='#f2ece6', hands=UP, fists=(1, 1), head=(0, -.08, .12)); f_b = person(fa, **FA)
cap = robot(1.02, .42, 250, 1.35)
solid(lambda P: np.maximum(ell(P, (-.02, 0, .745), (.192, .222, .172)), .80 - P[..., 2] + .25 * P[..., 0]), (-.3, -.3, .70), (.3, .3, .95), mat(BURG, .7), cap['head']); solid(lambda P: ell(P, (.215, 0, .838), (.15, .15, .015)), (.02, -.2, .80), (.40, .2, .88), mat('#5c0c14', .7), cap['head'], .005)
A2 = bubble(1.38, .36, 1.84, -1, [ring(.085), [(-.062, .058), (-.03, 0), (-.062, -.058)], [(.062, .058), (.03, 0), (.062, -.058)]])
Q2 = bubble(-.98, .38, 2.32, -1, [line((0, .09), (0, -.02)), [(-.002, -.075), (.002, -.077)]])

# ---------- 3. shopping with an AI that takes after the user ----------
TEAL = '#4f8a86'; HAIR = '#6b4632'
sh = empty((2.42, -.30, 0), rad(212))
SH = dict(top=TEAL, pants='#e6ddd2', skin='#f0c9ad', hair=HAIR, shoe='#5b5f66', style='bob', hands=(((.12, -.23, .18), (.33, -.12, .16)), ((.12, .23, .18), (.33, .12, .16))), fists=(1, 1), head=(0, .10, .22)); h_b = person(sh, **SH)
ct = empty((.72, 0, 0), 0, sh); WR = mat('#8b9298', .35)
B = lambda z, k: [(-.24 * k, -.17 * k, z), (.24 * k, -.17 * k, z), (.24 * k, .17 * k, z), (-.24 * k, .17 * k, z)]
for z, k in ((.42, .86), (.56, .93), (.70, 1.0)):
    q = B(z, k)
    for a, b in zip(q, q[1:] + q[:1]): cyl(a, b, .011, WR, ct, n=12)
for t in np.linspace(0, 1, 6):
    for k in (-1, 1): cyl((-.206 + .412 * t, k * .146, .42), (-.24 + .48 * t, k * .17, .70), .007, WR, ct, n=10)
for t in np.linspace(0, 1, 4):
    for k in (-1, 1): cyl((k * .206, -.146 + .292 * t, .42), (k * .24, -.17 + .34 * t, .70), .007, WR, ct, n=10)
box((0, 0, .42), (.40, .28, .012), WR, ct, .004)
for k in (-1, 1):
    cyl((-.24, k * .15, .70), (-.38, k * .13, 1.02), .012, WR, ct, n=12); cyl((-.20, k * .14, .42), (-.17, k * .15, .09), .012, WR, ct, n=12); cyl((.20, k * .14, .42), (.17, k * .15, .09), .012, WR, ct, n=12)
    for x in (-.17, .17): cyl((x, k * .15 - .015, .05), (x, k * .15 + .015, .05), .045, mat('#3b444b', .5), ct, n=20)
cyl((-.38, -.15, 1.02), (-.38, .15, 1.02), .018, mat(BURG, .6), ct, n=16)
box((-.09, -.04, .62), (.17, .15, .30), mat('#e0a08f', .8), ct, .02, (0, .08, .2)); box((.10, .04, .57), (.16, .16, .22), mat('#e8c878', .8), ct, .02, (0, 0, -.2)); solid(lambda P: ell(P, (.10, -.08, .74), (.055, .055, .055)), (0, -.17, .66), (.2, 0, .82), mat('#7fa07a', .7), ct, .006)
me = robot(1.02, -.62, 318, 1.22, mat(TEAL, .85, .25, 60)); HM = mat(HAIR, .6, .2)
solid(lambda P: ss(su(.03, ell(P, (-.025, 0, .725), (.205, .238, .178)), cone(P, (-.06, -.15, .62), (-.06, .15, .62), .10, .10)), cone(P, (.21, -.05, .665), (.21, .05, .665), .150, .150), .015), (-.32, -.32, .45), (.3, .32, .98), HM, me['head'], .006)
A3 = bubble(2.1, -.35, 1.98, 1, [line((-.07, -.085), (-.085, .03)), line((-.085, .03), (.085, .03)), line((.085, .03), (.07, -.085)), line((.07, -.085), (-.07, -.085)), [(-.04, .03), (-.032, .078), (0, .095), (.032, .078), (.04, .03)]])
Q3 = bubble(.36, -.80, 1.14, 1, [line((-.08, .0), (-.025, -.06)), line((-.025, -.06), (.09, .07))])

# ---------- around ----------
tree(-2.55, 1.05, .78, '#7fa07a', 1); tree(-1.75, 1.42, .62, '#9ab88a', 2); tree(2.55, 1.0, .82, '#8dab7f', 5); tree(1.85, 1.42, .6, '#7fa07a', 7)
for x, y, c in ((-2.75, -1.0, '#e8c878'), (-2.0, -1.45, '#f6efe4'), (-.45, -1.25, '#e9b7a8'), (.1, -1.5, '#e8c878'), (.45, -1.15, '#f6efe4'), (2.75, -1.05, '#e9b7a8'), (1.9, -1.5, '#f6efe4'), (-2.9, .2, '#e9b7a8'), (2.9, .25, '#e8c878')): flower(x, y, c, 1.5)

# ---------- talking ----------
N = 16; ease = lambda t: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, t))); mix = lambda a, b, t: tuple(arr(*a) * (1 - t) + arr(*b) * t); sin = lambda x: math.sin(x * math.pi)
size = lambda b, k: setattr(b, 'scale', (max(1e-4, b['s'] * k),) * 3)
def bounce(r, t, k, n=5): r['root'].location.z = .05 * k * abs(sin(t * n)); r['root'].rotation_euler.z = r['face'] + .10 * k * sin(t * n)
def pose(name, i):
    """frame i of 1..N; 0 is the still picture"""
    t = i / (N + 1); on = ease(t * 5) * ease((1 - t) * 5); a = ease((t - .22) * 6) * ease((1 - t) * 6)
    if name == 'history':       # the student looks up from the book, the AI answers
        size(A1, a); HEADS[s_b.name].rotation_euler = (0, .16 - .22 * on + .05 * on * sin(t * 6), .05); bounce(hat, t, on, 4); lift(hat, 1, -.0 + a * (1.1 + .15 * sin(t * 8))); lift(hat, -1, .35 * a)
    if name == 'game':          # both cheer
        size(Q2, a); fa.location.z = .10 * on * abs(sin(t * 4)); w = .05 * on * sin(t * 8)
        person(fa, **{**FA, 'hands': tuple((e, (h[0], h[1] + w, h[2] + abs(w))) for e, h in UP)}, into=f_b)
        bounce(cap, t, 1.6 * on, 5); [lift(cap, k, 1.15 + on * (.35 + .2 * sin(t * 10))) for k in (-1, 1)]; BALL.location.x = .42 + .16 * on; BALL.location.z = 1.40 + .06 * on; BALL.rotation_euler.y = 4 * math.pi * t
    if name == 'shop':          # the AI suggests, the user agrees
        size(Q3, a); HEADS[h_b.name].rotation_euler = (0, .10 + .12 * a * sin(t * 9), .22); bounce(me, t, on, 4); lift(me, -1, on * (1.0 + .15 * sin(t * 8))); lift(me, 1, .3 * on)
def rest():
    for b in (A1, Q2, Q3): size(b, 0)
    for r in (hat, me): bounce(r, 0, 0)
    for k in (-1, 1): lift(cap, k, 1.15); lift(hat, k, .5 if k > 0 else 0); lift(me, k, .5 if k < 0 else 0)
PLACE = dict(history=(60, 90, 640, 740), game=(380, 20, 1060, 560), shop=(720, 90, 1370, 740))

if __name__ == '__main__':
    av = sys.argv[1:]; every = int(av.pop(av.index('--every') + 1)) if '--every' in av else 1; av = [a for a in av if a != '--every']
    out, W, S = av[0], int(av[1]), int(av[2]); part, parts = map(int, av[3].split('/')); names = av[4:] or ['base', *PLACE]
    os.makedirs(out, exist_ok=True); stage(W, S, AZ, tz=.72); R = sc.render; R.use_persistent_data = True; sc.cycles.seed = 1; rest()
    if part == 0: json.dump({k: dict(frames=k, at=b[:2], box=b) for k, b in PLACE.items()}, open(f'{out}/boxes.json', 'w'))
    def shot(path): R.filepath = path; bpy.ops.render.render(write_still=True)
    if part == 0 and 'base' in names: shot(f'{out}/base.png')
    R.use_border = R.use_crop_to_border = True
    for name in PLACE:
        if name not in names: continue
        x0, y0, x1, y1 = PLACE[name]; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = x0 / 1400, x1 / 1400, 1 - y1 / 840, 1 - y0 / 840
        for i in range(1, N + 1, every):
            if i % parts == part: pose(name, i); shot(f'{out}/{name}-{i:02}.png')
        rest()
