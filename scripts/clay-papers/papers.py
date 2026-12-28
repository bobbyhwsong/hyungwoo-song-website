"""논문 그림이 없는 CHI EA '26 다섯 편의 설명용 점토 그림. 논문 Figure가 아니다.
usage: python papers.py out_dir WIDTH SAMPLES name   (deletion | reading | nurses | companion | control)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'clay-portrait'))
from lib3d import *

YEL, WHITE, SCREEN = '#eebb45', '#fbf8f4', '#2f3a44'
rad = math.radians
def bend(s, hand, pole=None):
    """elbow for a hand position, with both arm segments at a fixed length"""
    A, H = arr(.035, s * .175, .41), arr(*hand); u, f = .265, .29; d = H - A; L = np.linalg.norm(d)
    if L > .99 * (u + f): H = A + d * .99 * (u + f) / L; d = H - A; L = np.linalg.norm(d)
    d /= L; x = (u * u - f * f + L * L) / (2 * L); v = arr(*(pole or (-.2, s * .6, -1))); v -= d * (v @ d); v /= np.linalg.norm(v)
    return tuple(A + d * x + v * math.sqrt(max(u * u - x * x, 0))), tuple(H)
def head_f(P): return ell(P, (0, 0, .70), (.185, .215, .16))
def body_f(P): return cone(P, (0, 0, .20), (0, 0, .40), .17, .145)
def robot(x, y, z=0, rz=-90, s=1, hands=((.05, -.36, .50), (.05, .36, .50)), tilt=0):
    """the same small robot as in the two home scenes; hands = y-, y+"""
    e = empty((x, y, z), rad(rz)); e.scale = (s,) * 3; wh, sb = mat(WHITE, .35), mat('#86a3ad', .45)
    solid(body_f, (-.25, -.25, 0), (.25, .25, .6), wh, e); solid(lambda P: ell(P, (0, 0, .045), (.12, .12, .045)), (-.2, -.2, -.01), (.2, .2, .1), sb, e)
    h = empty((0, 0, 0), 0, e); h.rotation_euler = (0, tilt, 0)
    solid(head_f, (-.3, -.3, .5), (.3, .3, .9), wh, h)
    solid(lambda P: np.maximum(ell(P, (.03, 0, .70), (.168, .175, .115)), .08 - P[..., 0]), (.05, -.25, .5), (.3, .25, .9), mat(SCREEN, .2), h, .005)
    ey = mat('#c9f0ee', .3, 0, 0, 1.5)
    for k in (-1, 1): solid(lambda P: ell(P, (.183, k * .065, .72), (.012, .02, .028)), (.15, k * .065 - .04, .67), (.21, k * .065 + .04, .77), ey, h, .004)
    tube([(.187, -.03, .665), (.193, 0, .657), (.187, .03, .665)], .006, ey, h)
    cyl((0, 0, .85), (0, 0, .95), .01, sb, h); solid(lambda P: np.linalg.norm(P - arr(0, 0, .97), axis=-1) - .032, (-.05, -.05, .92), (.05, .05, 1.02), mat('#e8c878', .4, 0, 0, .6), h, .005)
    for k, w in zip((-1, 1), hands):
        a, w = arr(0, k * .15, .40), arr(*w); solid(lambda P: cone(P, a, w, .04, .045), np.minimum(a, w) - .08, np.maximum(a, w) + .08, sb, e)
    return e, h
def ball(c, r, m, p=None): return solid(lambda P: np.linalg.norm(P - arr(*c), axis=-1) - r, arr(*c) - r - .02, arr(*c) + r + .02, m, p, max(.004, r / 14))
def thread(pts, r, m, p=None):
    cu = bpy.data.curves.new('y', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True
    s = cu.splines.new('POLY'); s.points.add(len(pts) - 1)
    for q, pt in zip(s.points, pts): q.co = (*pt, 1)
    cu.materials.append(m); o = bpy.data.objects.new('y', cu); col.objects.link(o); o.parent = p; return o
def book(p, w=.27, d=.36):
    """open book lying flat, spine along x of the parent; readers look along +x"""
    box((0, 0, .012), (d + .03, 2 * w + .03, .02), mat(BURG, .6), p, .008)
    for s in (-1, 1):
        solid(lambda P: np.maximum.reduce([np.abs(P[..., 0]) - d / 2, np.abs(P[..., 1] - s * w / 2) - w / 2, P[..., 2] - .05 - .028 * np.sin(np.clip(np.abs(P[..., 1]) / w, 0, 1) * math.pi), .015 - P[..., 2]]),
              (-d / 2 - .02, min(0, s * w) - .02, 0), (d / 2 + .02, max(0, s * w) + .02, .11), mat('#fffdf8', .8), p, .006)
        for i in range(4): box((d * (.30 - .19 * i), s * w * .5, .083), (.018, w * (.62 if i < 3 else .4), .006), mat('#b9b0a8', .8), p, .002)

def deletion():
    """the file goes into the bin, but what the AI learned from it stays in the AI"""
    e, h = robot(-.52, 0, rz=-68, s=1.35, hands=((.10, -.33, .30), (.24, .30, .46)))
    y = mat(YEL, .5); n = lambda P: .018 * np.sin(P[..., 1] * 31 + 1) * np.sin(P[..., 2] * 27 + 2)
    solid(lambda P: np.maximum(body_f(P) - .006, su(.05, ell(P, (.15, .02, .30), (.12, .10, .11)), ell(P, (.12, -.09, .19), (.1, .07, .07))) + n(P)), (-.25, -.25, 0), (.27, .25, .6), y, e, .005)
    solid(lambda P: np.maximum(head_f(P) - .006, su(.05, ell(P, (.02, .13, .84), (.12, .12, .085)), ell(P, (-.02, .20, .74), (.10, .06, .08))) + n(P)), (-.3, -.3, .5), (.3, .3, .92), y, h, .005)
    b = empty((.62, -.05, 0)); g = mat('#8b97a0', .5)
    solid(lambda P: np.maximum(np.maximum(cone(P, (0, 0, -.6), (0, 0, 1.4), .17, .43), np.maximum(.01 - P[..., 2], P[..., 2] - .72)), -np.maximum(cone(P, (0, 0, -.6), (0, 0, 1.4), .135, .395), .06 - P[..., 2])), (-.45, -.45, -.02), (.45, .45, .8), g, b, .01)
    bpy.ops.mesh.primitive_torus_add(major_radius=.325, minor_radius=.026, major_segments=64, location=(0, 0, .72)); o = bpy.context.object; o.data.materials.append(mat('#6d7a84', .5)); o.data.shade_smooth(); o.parent = b
    f = empty((.0, .0, .84), 0, b); f.rotation_euler = (rad(-8), rad(14), 0)
    box((0, 0, 0), (.40, .025, .52), y, f, .012)
    for i in range(4): box((-.03 if i == 3 else 0, -.016, .17 - .075 * i), (.20 if i == 3 else .27, .008, .026), mat('#fff6dc', .7), f, .003)
    return dict(w=2.35, tz=.60)

def desk(x):
    m = mat('#c99c70', .6); e = empty((x, 0, 0)); box((0, 0, .60), (1.34, .66, .06), m, e, .02)
    for a in (-1, 1): box((a * .60, .0, .285), (.06, .56, .57), mat('#b98457', .6), e, .015)
    return e
def reading():
    """the same help, two readers: one keeps thinking, the other hands the reading over"""
    for x in (-.84, .84): desk(x)
    a = empty((-1.02, .42, 0), rad(-86)); person(a, '#4f8088', '#37424f', '#e8bb9b', '#2b2221', '#f2ece6', pelvis=.46, style='bob', legs=(((.3, -.1, .44), (.3, -.1, .12)), ((.3, .1, .44), (.3, .1, .12))),
        hands=(bend(-1, (.34, -.20, .22)), bend(1, (.20, .055, .53), (.6, .5, -1))), head=(0, .16, -.08))
    k = empty((-1.02, -.08, .632), rad(-90)); k.rotation_euler = (0, 0, rad(90)); book(k)
    robot(-.42, .02, .63, rz=-140, s=.62, hands=((.05, -.33, .30), (.40, .20, .30)))
    e = talk_bubble(-1.42, .3, 1.62, 1, 0); e.scale = (1.25,) * 3
    ball((0, -.045, .035), .062, mat(YEL, .4, 0, 0, .35), e); box((0, -.045, -.045), (.05, .04, .045), mat('#6d7a84', .5), e, .008)
    b = empty((1.06, .46, 0), rad(-90)); t = person(b, '#d98873', '#37424f', '#f0c9a8', '#7a4a2c', '#f2ece6', pelvis=.46, style='short', legs=(((.3, -.1, .44), (.3, -.1, .12)), ((.3, .1, .44), (.3, .1, .12))),
        hands=(((.05, -.36, .34), (.20, -.13, .46)), ((.05, .36, .34), (.20, .13, .46))), head=(rad(20), .25, .2))
    t.rotation_euler.y = rad(50)
    r, h = robot(.50, -.04, .63, rz=-90, s=.72, hands=((.24, -.24, .30), (.24, .24, .30)), tilt=.12)
    k = empty((.27, 0, .34), 0, r); k.rotation_euler = (0, rad(-62), 0); k.scale = (.85,) * 3; book(k)
    return dict(w=3.35, tz=.88)

def nurses():
    """a tangle of complaints becomes blocks on a screen the nurse arranges herself"""
    m = '#5f9aa0'; p = empty((-.62, -.1, 0), rad(-28))
    b = person(p, m, m, '#e8bb9b', '#3a2a24', '#fbf6ee', style='bun', hands=(bend(-1, (.44, -.02, .40)), bend(1, (.20, .24, .02))), head=(0, 0, -.35))
    st = mat('#37424f', .4); tube([(-.06, -.07, .53), (.10, -.10, .47), (.175, -.06, .30), (.185, 0, .24), (.175, .06, .30), (.10, .10, .47), (-.06, .07, .53)], .012, st, b)
    tube([(.185, 0, .24), (.18, .0, .18), (.175, .0, .13)], .011, st, b); cyl((.165, 0, .12), (.195, 0, .12), .032, mat('#c9ced1', .3), b)
    s = empty((.48, .10, 0), rad(-14)); box((0, 0, .86), (1.02, .06, 1.24), mat(SCREEN, .35), s, .05); box((0, -.028, .86), (.92, .02, 1.13), mat('#fffdf8', .6), s, .02)
    for x in (-.3, .3): cyl((x, .02, .0), (x, .02, .3), .03, mat('#8b97a0', .4), s); box((x, .02, .015), (.10, .40, .03), mat('#8b97a0', .4), s, .012)
    F = -.06
    box((0, F, 1.31), (.80, .05, .13), mat('#5f9aa0', .6), s, .02); box((-.21, F, 1.01), (.38, .05, .34), mat(YEL, .6), s, .02)
    box((.21, F, 1.01), (.38, .05, .34), mat('#e3a08c', .6), s, .02)
    for i in range(2): box((.10, F, .70 - .14 * i), (.60, .05, .09), mat('#c5d3cf', .6), s, .02)
    for i in range(2): box((-.30, F - .01, .70 - .14 * i), (.09, .06, .09), mat(BURG if i == 0 else '#c5d3cf', .6), s, .018)
    box((0, F, .41), (.80, .05, .13), mat('#dfe5df', .6), s, .02)
    e = talk_bubble(-1.06, -.1, 1.86, 1, 0); e.scale = (1.5,) * 3; r = np.random.default_rng(3); t = np.linspace(0, 1, 160)
    thread([(.115 * math.sin(19 * a + 1.2) * math.cos(4 * a), -.042 - .008 * math.sin(40 * a), .078 * math.sin(26 * a + .4) * math.cos(7 * a + .3)) for a in t], .0085, mat(BURG, .6), e)
    robot(1.22, -.28, 0, rz=-150, s=.80, hands=((.12, -.33, .46), (.25, .22, .55)))
    return dict(w=3.0, tz=1.02, tx=.09)

def companion():
    """listening alone leaves the tangle; the robot helps wind it into a ball"""
    w = mat('#c99c70', .6)
    for y in (-.17, .0, .17): box((0, y, .43), (2.0, .14, .045), w, None, .015)
    for z in (.70, .87): box((0, .30, z), (2.0, .04, .13), w, None, .015)
    for x in (-.82, .82):
        box((x, 0, .21), (.06, .46, .42), mat('#4b5259', .5), None, .012); box((x, .335, .50), (.06, .04, .90), mat('#4b5259', .5), None, .012)
    p = empty((-.42, .06, 0), rad(-68)); person(p, '#6f8fae', '#37424f', '#e8bb9b', '#2b2221', '#f2ece6', pelvis=.56, style='long', legs=(((.38, -.10, .55), (.42, -.10, .14)), ((.38, .10, .55), (.42, .10, .14))),
        hands=(bend(-1, (.32, -.13, .16)), bend(1, (.32, .15, .16))), head=(0, .16, .30))
    y = mat(BURG, .8, .3); r = np.random.default_rng(5); c = arr(-.29, -.27, .80); pts = []
    for a in np.linspace(0, 1, 420):
        d = arr(math.sin(47 * a) * math.cos(13 * a), math.cos(31 * a + 1) * math.sin(17 * a), math.sin(39 * a + 2)); pts.append(c + d * arr(.21, .16, .15) * (.72 + .35 * math.sin(23 * a)))
    b = arr(.52, -.33, .84); link = [pts[-1] * (1 - t) + (b + arr(-.13, 0, 0)) * t + arr(0, -.03, -.16) * 4 * t * (1 - t) for t in np.linspace(0, 1, 30)][1:]
    thread(pts + link, .0135, y)
    ball(b, .135, y)
    for k in range(3):
        ax = [arr(.2, .5, 1), arr(1, -.4, .3), arr(-.5, -.6, .7)][k]; ax /= np.linalg.norm(ax); u = np.cross(ax, arr(0, 1, .2)); u /= np.linalg.norm(u); v = np.cross(ax, u)
        for q in np.linspace(-.08, .08, 6): R = math.sqrt(.142 ** 2 - q * q); thread([b + ax * q + R * (u * math.cos(t) + v * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 50)], .0125, y)
    robot(.56, -.02, .455, rz=-100, s=1.0, hands=((.27, -.17, .34), (.27, .17, .34)), tilt=.08)
    return dict(w=2.35, tz=.80)

def control():
    """the rain is not theirs to stop, the umbrella is theirs to open"""
    p = empty((-.10, 0, 0), rad(-80)); H = (.24, .20, .50)
    b = person(p, '#f3efe8', '#37424f', '#e8bb9b', '#2b2221', '#5a4437', style='short', collar='#e3ddd3', hands=(((-.01, -.26, .17), (.07, -.27, -.06)), bend(1, H, (.1, .6, -1))), head=(0, -.10, .12))
    tube([(.06, -.075, .49), (.165, -.03, .32), (.19, 0, .20), (.165, .03, .32), (.06, .075, .49)], .008, mat('#4f8088', .6), b); box((.195, 0, .14), (.012, .10, .13), mat(WHITE, .5), b, .006); box((.203, 0, .155), (.006, .05, .05), mat('#4f8088', .6), b, .002)
    bc = empty((.07, -.27, -.31), 0, b); box((0, 0, 0), (.30, .09, .23), mat('#b98457', .5), bc, .025); tube([(-.06, 0, .11), (-.05, 0, .17), (.05, 0, .17), (.06, 0, .11)], .011, mat('#8d5f3a', .5), bc)
    a = arr(*H); cyl(a + arr(0, 0, -.16), a + arr(0, 0, .82), .013, mat('#4b5259', .4), b); tube([a + arr(0, 0, -.15), a + arr(0, 0, -.22), a + arr(.03, 0, -.25), a + arr(.06, 0, -.21)], .017, mat('#8d5f3a', .5), b)
    um = empty(a + arr(0, 0, .45), 0, b); R = .84
    def canopy(P):
        th = np.arctan2(P[..., 1], P[..., 0]); q = np.linalg.norm(P[..., :2], axis=-1); rib = np.abs(np.sin(4 * th))
        z = .40 * (1 - (q / R) ** 2) + .045 * rib * (q / R) ** 2
        return np.maximum(np.abs(P[..., 2] - z) * .72 - .010, q - R + .06 * rib)
    solid(canopy, (-.95, -.95, -.08), (.95, .95, .5), mat(BURG, .6, .2), um, .014); cyl((0, 0, .39), (0, 0, .47), .014, mat('#4b5259', .4), um)
    robot(.42, -.22, 0, rz=-112, s=.86, hands=((.10, -.34, .32), (.16, .30, .60)), tilt=-.12)
    c = empty((.02, .25, 2.60)); solid(lambda P: su(.08, *[ell(P, q, r) for q, r in (((-.42, 0, -.02), (.28, .22, .19)), ((-.10, 0, .10), (.34, .27, .27)), ((.30, 0, .04), (.32, .24, .22)), ((.60, 0, -.05), (.2, .17, .14)))]), (-.8, -.4, -.35), (.9, .4, .5), mat('#a9b4bd', .9, .3), c, .016)
    g = np.random.default_rng(2)
    for x, z in ((-1.02, 1.95), (-.88, 1.42), (-1.14, 1.05), (-.98, .60), (1.0, 2.05), (.94, 1.46), (1.14, 1.12), (1.02, .66), (-.62, 2.26), (.62, 2.27), (-.22, 2.30), (.22, 2.27)):
        solid(lambda P: cone(P, (0, 0, 0), (.0, 0, .105), .030, .004), (-.05, -.05, -.05), (.05, .05, .13), mat('#6f9fbf', .25), empty((x, .0, z)), .005)
    return dict(w=3.9, tz=1.49)

if __name__ == '__main__':
    out, W, S, name = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; v = globals()[name]()
    os.makedirs(out, exist_ok=True); stage(W, S, v.get('az', 0), el=12, tz=v['tz'], tx=v.get('tx', 0), dist=16.6, lens=36 * 16.6 / v['w'])
    for o in sc.objects:
        if o.is_shadow_catcher: o.location.z = 0
    sc.render.resolution_y = round(W * .833); sc.render.filepath = f'{out}/{name}.png'; bpy.ops.render.render(write_still=True)
