"""형우 점토 인형 흉상. usage: me.py outdir size samples frames|preview
머리는 +x를 보고, 보는 사람 오른쪽이 +y. 고개는 목을 축으로 돌고 몸은 그대로 있음."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib3d import *

out, SIZE, SAMPLES, MODE = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
SKIN, HAIR = mat('#f0c3a1', .6), mat('#17110f', .58)
smax = lambda k, *d: -su(k, *[-e for e in d])

def path(P, pts, rs):
    return su(.02, *[cone(P, a, b, ra, rb) for a, b, ra, rb in zip(pts[:-1], pts[1:], rs[:-1], rs[1:])])

# ---------- head ----------
PIV = Vector((-.12, 0, -.62))
head = empty(PIV); inner = empty(-PIV, 0, head)

def skull(P):
    g = su(.22, ell(P, (0, 0, .12), (.86, .79, .92)), ell(P, (.14, 0, -.42), (.68, .66, .53)))
    for s in (-1, 1):
        g = su(.16, g, ell(P, (.52, s * .36, -.29), (.23, .27, .23)))          # cheeks lifted by the smile
    g = su(.07, g, cone(P, (.80, 0, .16), (.90, 0, -.10), .05, .10), ell(P, (.90, 0, -.13), (.115, .115, .095)))
    for s in (-1, 1):
        g = su(.05, g, ell(P, (.84, s * .10, -.155), (.08, .07, .065)))
    return g
# closed mouth: a thin line whose corners rise a little
Z0, W = -.455, .215
smile = lambda y: Z0 + .062 * np.clip(np.abs(y) / W, 0, 1.2) ** 2.2
def line(Q, r):
    y, z = Q[..., 0], Q[..., 1]; over = np.clip(np.abs(y) - W, 0, None)
    return np.sqrt((z - smile(y)) ** 2 * .8 + over ** 2) - r * (1 - .45 * np.clip(np.abs(y) / W, 0, 1))
def face(P):
    g = su(.06, skull(P), ell(P, (.795, 0, Z0 - .075), (.075, .13, .045)))              # lower lip
    g = ss(g, smax(.02, line(P[..., 1:], .022), -(skull(P) + .035), .3 - P[..., 0]), .03)
    for s in (-1, 1): g = ss(g, ell(P, (.80, s * (W + .03), Z0 + .072), (.03, .012, .024)), .05)   # dimples
    for s in (-1, 1):
        ear = ss(ell(P, (-.02, s * .84, -.02), (.15, .085, .23)), ell(P, (.07, s * .90, .0), (.08, .06, .14)), .03)
        g = su(.05, g, ear)
    return g
solid(face, (-1.05, -1.05, -1.15), (1.2, 1.05, 1.2), SKIN, inner, .016)
def on_face(shape, t, m, lo, hi, h=.009, parent=None, k=.03):
    """a raised patch that follows the face, cut by a 2-D (y, z) outline"""
    solid(lambda P: smax(k, skull(P) - t, shape(P[..., 1:]), .3 - P[..., 0]), lo, hi, m, parent or inner, h)
def cap(Q, a, b, ra, rb):
    a, b = arr(*a), arr(*b); d = b - a; t = np.clip(((Q - a) @ d) / (d @ d), 0, 1)
    return np.linalg.norm(Q - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
on_face(lambda Q: line(Q, .017), -.006, mat('#8f4a40', .7), (.3, -.35, -.6), (1.1, .35, -.25), .006, None, .008)
eyes = empty((0, 0, 0), 0, inner); lids = empty((0, 0, 0), 0, inner)
for s in (-1, 1):
    brow = lambda Q: su(.03, cap(Q, (s * .165, .355), (s * .40, .375), .048, .054), cap(Q, (s * .40, .375), (s * .575, .325), .054, .03))
    on_face(brow, .035, HAIR, (.2, s * .37 - .32, .2), (1.1, s * .37 + .32, .5))
    c = arr(s * .325, .115)
    on_face(lambda Q: ell(Q, c, (.086, .074)), .022, mat('#1b1413', .55), (.3, c[0] - .16, -.05), (1.1, c[0] + .16, .28), .007, eyes)
    on_face(lambda Q: ell(Q, c + arr(.027, .026), (.020, .020)), .036, mat('#ffffff', .3, 0, 0, .6), (.3, c[0] - .1, 0), (1.1, c[0] + .12, .28), .005, eyes, .012)
    lid = lambda Q: np.abs(np.linalg.norm((Q - (c - arr(0, .07))) * arr(1, 1.15), axis=-1) - .125) - .019
    on_face(lambda Q: smax(.01, lid(Q), (c[1] - .01) - Q[..., 1]), .02, mat('#1b1413', .4), (.3, c[0] - .2, -.05), (1.1, c[0] + .2, .3), .007, lids, .012)

# ---------- hair: locks combed out from a part near the front, as in the photo ----------
PART = arr(.52, .06, .85); PART /= np.linalg.norm(PART)
AZ = [0, 9, 22, 36, 52, 70, 84, 100, 128, 155, 180]
EL = [.72, .62, .47, .42, .41, .22, .02, .20, -.22, -.48, -.55]
C = arr(-.04, 0, .20)
def lock(az, w, lift):
    z = np.interp(abs(az), AZ, EL) + lift; a = math.radians(az)
    r = math.sqrt(max(.05, 1 - ((z - .12) / .95) ** 2))
    e = arr(math.cos(a) * r * .88, math.sin(a) * r * .84, z)
    pts, rs = [], []
    for t in np.linspace(0, 1, 5):
        d = PART * (1 - t) + (e - C) / np.linalg.norm(e - C) * t + arr(0, 0, (.42 if abs(az) < 105 else .12) * t * (1 - t)); d /= np.linalg.norm(d)
        k = 1 / np.linalg.norm(d / arr(.93, .85, 1.0)); q = C + d * k * (1.0 + .06 * math.sin(math.pi * t))
        pts.append(q if t < 1 else e); rs.append((.10, .17, .175, .135, .05)[len(rs)] * w)
    return pts, rs
rng = np.random.default_rng(4)
LOCKS = [lock(a + rng.uniform(-2, 2), rng.uniform(.88, 1.1), rng.uniform(-.035, .035)) for a in
         (-12, -26, -41, -58, -76, -96, -118, -142, -166, 170, 146, 120, 97, 77, 60, 45, 31, 17)]
def hair(P):
    g = ell(P, (-.10, 0, .24), (.86, .83, .86))
    g = ss(g, su(.05, ell(P, (.78, 0, .02), (.62, .72, .62)), ell(P, (.35, 0, -.75), (.9, 1.3, .72))), .04)
    for p, r in LOCKS: g = su(.028, g, path(P, p, r))
    for s in (-1, 1): g = ss(g, ell(P, (.0, s * .92, -.04), (.17, .17, .25)), .03)   # room for the ears
    return g
solid(hair, (-1.2, -1.15, -.85), (1.15, 1.15, 1.4), HAIR, inner, .0165)

# ---------- body (does not turn) ----------
BODY0 = len(col.objects)
SHIRT = mat('#f7f5f1', .85, .2, 40)
solid(lambda P: cone(P, (-.10, 0, -.60), (-.16, 0, -1.55), .43, .46), (-.7, -.6, -1.7), (.5, .6, -.35), SKIN, None, .02)
def torso(P):
    g = su(.25, cone(P, (-.18, -.78, -1.86), (-.18, .78, -1.86), .42, .42), ell(P, (-.14, 0, -2.2), (.62, 1.05, .85)))
    return ss(g, cone(P, (-.10, 0, -1.2), (-.12, 0, -1.7), .47, .43), .02)
solid(torso, (-1, -1.4, -2.6), (.8, 1.4, -1.1), SHIRT, None, .022)
def collar(P):
    r = np.sqrt(((P[..., 0] + .13) / 1.0) ** 2 + P[..., 1] ** 2)
    top = -1.13 - .22 * np.clip((P[..., 0] + .1) / .5, 0, 1); a = np.abs(P[..., 1])
    drop = -1.50 - .30 * np.clip((P[..., 0] - .02) / .42, 0, 1) * np.clip(a / .16, 0, 1)
    slope = .52 + .32 * np.clip(top - P[..., 2], 0, 1)
    wedge = (.055 + .30 * np.clip(-1.30 - P[..., 2], 0, 1)) - np.where(P[..., 0] > .1, a, 9)
    return smax(.03, np.abs(r - slope) * .9 - .04, P[..., 2] - top, drop - P[..., 2], wedge)
solid(collar, (-1, -1, -2.0), (.9, 1, -1.0), SHIRT, None, .014)
def tie(P):
    knot = np.maximum(cone(P, (.45, 0, -1.40), (.50, 0, -1.58), .115, .075, (.8, 1, 1)), -1.62 - P[..., 2])
    w = .085 + .16 * np.clip(-1.6 - P[..., 2], 0, 1)
    blade = smax(.03, np.abs(P[..., 0] - (.50 + .10 * np.clip(-1.6 - P[..., 2], 0, 1))) - .05, np.abs(P[..., 1]) - w, P[..., 2] + 1.58)
    return su(.02, knot, blade)
bands = [('#1f6b4d', -1.0, -1.66), ('#1d2747', -1.66, -1.71), ('#e8973a', -1.71, -1.75), ('#1d2747', -1.75, -1.80), ('#1f6b4d', -1.80, -2.4)]
for c, a, b in bands:
    solid(lambda P: np.maximum.reduce([tie(P), P[..., 2] + .25 * P[..., 1] - a, b - P[..., 2] - .25 * P[..., 1]]), (.2, -.4, -2.4), (.85, .4, -1.2), mat(c, .9, .4, 90), None, .012)

for o in list(col.objects)[BODY0:]: o.location.z += .20

# ---------- light, camera ----------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (1, .98, .96, 1); bg.inputs[1].default_value = .55
for loc, size, pw, c in (((5, -4, 4.5), 3, 420, (1, .95, .9)), ((4, 5, 1), 5, 130, (.92, .96, 1)), ((-4, 1, 4), 3, 260, (1, .97, .93))):
    l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = pw; l.color = c
    o = bpy.data.objects.new('a', l); col.objects.link(o); o.location = loc
    o.rotation_euler = (Vector((0, 0, -.2)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); col.objects.link(cam); sc.camera = cam
cd.type = 'PERSP'; cd.lens = 92; cd.sensor_width = 36
cam.location = (9.2, 0, .05); cam.rotation_euler = (Vector((0, 0, -.28)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.samples = SAMPLES; cy.use_denoising = True; cy.max_bounces = 5; cy.adaptive_threshold = .03
sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.use_persistent_data = True
sc.render.resolution_x = SIZE; sc.render.resolution_y = SIZE; sc.render.image_settings.color_mode = 'RGBA'
os.makedirs(out, exist_ok=True)

def pose(yaw, pitch, blink=False):
    """yaw > 0 looks to the viewer's right, pitch > 0 looks down (degrees)"""
    head.rotation_euler = (math.radians(-yaw * .12), math.radians(pitch), math.radians(yaw))
    eyes.rotation_euler = (0, math.radians(pitch * .18), math.radians(yaw * .13))
    for e, hide in ((eyes, blink), (lids, not blink)):
        for o in e.children: o.hide_render = hide
def shot(name, *a):
    pose(*a); sc.render.filepath = os.path.join(out, name); bpy.ops.render.render(write_still=True)
if MODE == 'preview':
    for n, a in (('front', (0, 0)), ('left', (-34, 14)), ('up', (24, -16)), ('blink', (0, 0, True))): shot(n + '.png', *a)
else:
    i, n = map(int, MODE.split('/'))          # worker i of n
    jobs = [(b, r, c) for b in (0, 1) for r in range(5) for c in (range(3, 10) if b else range(13))]
    for b, r, c in jobs[i::n]: shot(f'{b}-{r}-{c}.png', (c - 6) * 6, (r - 2) * 8, bool(b))
