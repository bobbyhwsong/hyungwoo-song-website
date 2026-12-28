"""링크 미리보기 그림의 장면: 홈의 '나무 아래 친구들' 한가운데에 형우 점토 인형이 서서 손을 흔든다.
usage: python scene.py out.png WIDTH SAMPLES [x0 y0 x1 y1]   (자를 곳, 0~1)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'clay-friends'))
from friends import *

# the head is the one from the home portrait (me.py), made smaller
src = open(os.path.join(HERE, '..', 'clay-portrait', 'me.py')).read(); src = src[src.index('SKIN, HAIR ='):src.index('# ---------- body')]
exec(src); [setattr(o, 'hide_render', True) for o in lids.children]
ct.location.x -= .26; ch.location.x += .20          # room for one more
root = empty((-.04, -1.28, 0), math.radians(-80)); W1 = '#f7f5f1'
b = person(root, W1, '#37424f', '#f0c3a1', '#17110f', '#5a4437', style='short', collar=W1,
           hands=(((-.01, -.25, .17), (.07, -.255, -.06)), ((.10, .31, .30), (.13, .37, .57))))
h = HEADS[b.name]
for o in list(h.children_recursive): bpy.data.objects.remove(o)
K = .168; head.parent = h; head.scale = (K,) * 3; head.location = (-.02, 0, .02); head.rotation_euler = (0, math.radians(-21), 0)   # look up at the camera
def tie(P):
    w = .020 + .022 * np.clip((.44 - P[..., 2]) / .3, 0, 1); front = .155 + .02 * np.clip((.44 - P[..., 2]) / .2, 0, 1)
    blade = np.maximum.reduce([np.abs(P[..., 0] - front) - .012, np.abs(P[..., 1]) - w, P[..., 2] - .44, .10 - P[..., 2]])
    return su(.01, blade, ell(P, (.150, 0, .445), (.026, .030, .026)))
solid(tie, (.08, -.08, .05), (.24, .08, .50), mat('#1f6b4d', .9, .4, 90), b, .005)

out, W, S = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); stage(W, S, 8, tz=.94)
if len(sys.argv) > 4:
    x0, y0, x1, y1 = map(float, sys.argv[4:8]); R = sc.render; R.use_border = R.use_crop_to_border = True
    R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = x0, x1, 1 - y1, 1 - y0
sc.render.filepath = out; bpy.ops.render.render(write_still=True)
