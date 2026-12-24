"""공용 도구: 재질, 기본 도형, 사람, 땅, 조명, 카메라"""
import sys, math, bpy, numpy as np
from skimage.measure import marching_cubes
from mathutils import Vector, Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; col = sc.collection

# ---------- materials ----------
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
MC={}
def mat(h, rough=.75, sheen=0, noise=0, emit=0):
    k=(h,rough,sheen,noise,emit)
    if k in MC: return MC[k]
    m=bpy.data.materials.new(h); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=rough
    b.inputs['Sheen Weight'].default_value=sheen
    if emit: b.inputs['Emission Color'].default_value=lin(h); b.inputs['Emission Strength'].default_value=emit
    if noise:
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.12; u.inputs['Distance'].default_value=.01
        nt.links.new(t.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal'])
    MC[k]=m; return m
CLAY='#ebe2de'
# ---------- primitives ----------
def add(me, m, parent=None, smooth=True):
    o=bpy.data.objects.new('o',me); col.objects.link(o); me.materials.append(m)
    if smooth: me.shade_smooth()
    if parent: o.parent=parent
    return o
def box(c, s, m, p=None, bev=.012, rot=(0,0,0)):
    x,y,z=[v/2 for v in s]
    v=[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('b'); me.from_pydata(v,[],f)
    o=add(me,m,p,False); o.location=c; o.rotation_euler=rot
    b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(s)*.45); b.segments=3; b.harden_normals=True
    me.shade_smooth(); return o
def cyl(a,b,r,m,p=None,r2=None,n=40):
    a,b=Vector(a),Vector(b); d=b-a
    import bmesh; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length)
    me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free()
    o=add(me,m,p); o.matrix_basis=Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()
    bv=o.modifiers.new('b','BEVEL'); bv.width=min(.006,r*.4); bv.segments=2; bv.limit_method='ANGLE'; bv.harden_normals=True
    return o
def tube(pts,r,m,p=None):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=4; cu.use_fill_caps=True
    s=cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for q,pt in zip(s.bezier_points,pts): q.co=pt; q.handle_left_type=q.handle_right_type='AUTO'
    cu.materials.append(m); o=bpy.data.objects.new('t',cu); col.objects.link(o); o.parent=p; return o
# ---------- signed-distance bodies ----------
def cone(P,a,b,ra,rb,sq=(1,1,1)):
    sq=np.array(sq); P=P/sq; a=np.array(a)/sq; b=np.array(b)/sq
    d=b-a; t=np.clip(((P-a)@d)/max(d@d,1e-9),0,1)
    return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def ell(P,c,r):
    r=np.array(r); q=(P-np.array(c)); k=np.linalg.norm(q/r,axis=-1); g=np.linalg.norm(q/r**2,axis=-1)
    return k*(k-1)/np.maximum(g,1e-6)
def su(k,*d):
    r=d[0]
    for e in d[1:]:
        h=np.clip(.5+.5*(e-r)/k,0,1); r=e*(1-h)+r*h-k*h*(1-h)
    return r
def ss(a,b,k): return -su(k,-a,b)          # smooth a minus b
def solid(f,lo,hi,m,p,h=.0075):
    ax=[np.arange(l,u,h) for l,u in zip(lo,hi)]
    P=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32)
    v,fa,_,_=marching_cubes(f(P),0,spacing=(h,)*3); v+=np.array(lo)
    me=bpy.data.meshes.new('s'); me.from_pydata(v.tolist(),[],fa.tolist())
    return add(me,m,p)
def empty(loc=(0,0,0),rz=0,p=None):
    o=bpy.data.objects.new('e',None); col.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rz); o.parent=p; return o


BURG='#8d121e'
ARMS,HEADS={},{}
def arr(*v): return np.array(v,float)
def person(p, top, pants, skin, hair, shoe, pelvis=.86, legs=None, hands=None, style='short', head=(0,0,0), M=None, shorts=False, blade=None, skirt=None, glasses=False, wide=1, collar=None, fists=(0,0), into=None):
    """facing +x. legs/hands = ((knee,ankle)|(elbow,hand)) for y-, y+ ; hands are relative to the pelvis.
    into = a body returned earlier: only its torso, arms and hands are built again (for animation)."""
    q=(lambda h,*a:M) if M else mat
    T,PA,SK,H,SH=q(top,.85,.25,60),q(pants,.85,.2,60),q(skin,.55),q(hair,.6,.2),q(shoe,.5)
    legs=legs or (((.02,-.09,.46),(-.01,-.095,.12)),((.02,.09,.46),(-.01,.095,.12)))
    hands=hands or (((-.01,-.25,.17),(.07,-.255,-.06)),((-.01,.25,.17),(.07,.255,-.06)))
    b=into or empty((0,0,pelvis),0,p); pz=pelvis
    if into:
        for o in ARMS[b.name]: bpy.data.objects.remove(o)
    def lg(P):
        d=[ell(P,(-.01,0,pz),(.13,.165*wide,.12))]
        for s,(k,an) in zip((-1,1),legs):
            k,an=arr(*k),arr(*an); e=k+(an-k)*(.12 if shorts else .97)
            d.append(su(.03,cone(P,(0,s*.085*wide,pz-.01),k,.095,.07),cone(P,k,e,.07,.066 if shorts else .054)))
        return su(.035,*d)
    if not into:
        L=np.array([x for l in legs for x in l]); lo=np.minimum(L.min(0),[0,0,pz])-.2; hi=np.maximum(L.max(0),[0,0,pz])+.2
        solid(lg,lo,hi,PA,p)
        if skirt: solid(lambda P:np.maximum(cone(P,(0,0,pz+.02),(0,0,pz-.42),.15,.25),(pz-.40)-P[...,2]),(-.35,-.35,pz-.5),(.35,.35,pz+.25),q(skirt,.85,.2,60),p)
        for i,(s,(k,an)) in enumerate(zip((-1,1),legs)):
            k,an=arr(*k),arr(*an)
            if blade==i:
                m=mat('#4b5259',.35); d=an-k
                cyl(k+d*.18,k+d*.42,.05,mat('#c9ced1',.35),p,.034)
                tube([k+d*.40,k+d*.72+arr(-.055,0,0),an+arr(-.05,0,-.03),an+arr(.03,0,-.103),an+arr(.13,0,-.098)],.019,m,p); continue
            if shorts: solid(lambda P:cone(P,k,an,.056,.043),np.minimum(k,an)-.09,np.maximum(k,an)+.09,SK,p)
            solid(lambda P:np.maximum(su(.03,ell(P,an+arr(.012,0,-.07),(.075,.052,.065)),ell(P,an+arr(.09,s*.005,-.088),(.09,.053,.05))),(an[2]-.118)-P[...,2]),an-arr(.12,.1,.15),an+arr(.24,.1,.05),SH,p)
    def torso(P):
        t=su(.07,cone(P,(-.01,0,.035),(.03,0,.295),.135*wide,.135*wide,(.95,1.2,1)),cone(P,(.035,-.115*wide,.42),(.035,.115*wide,.42),.075,.075))
        ar=[]
        for s,(el,ha) in zip((-1,1),hands):
            e,w=arr(*el),arr(*ha); ar.append(su(.02,cone(P,(.035,s*.175*wide,.41),e,.066,.052),cone(P,e,e+(w-e)*.86,.052,.043)))
        t=su(.03,t,*ar); return ss(t,cone(P,(.05,0,.485),(.07,0,.635),.058,.075),.012)
    A=np.array([x for l in hands for x in l]); lo=np.minimum(A.min(0),[-.05,-.12*wide,0])-.15; hi=np.maximum(A.max(0),[.1,.12*wide,.45])+.13
    ARMS[b.name]=[solid(torso,lo,hi,T,b)]
    bpy.ops.mesh.primitive_torus_add(major_radius=.062,minor_radius=.014,location=(.052,0,.487),rotation=(0,.12,0)); o=bpy.context.object; o.data.materials.append(q(collar,.8) if collar else T); o.data.shade_smooth(); o.parent=b
    for s,(el,ha),fi in zip((-1,1),hands,fists):
        e,w=arr(*el),arr(*ha); d=(w-e)/np.linalg.norm(w-e); th=w+d*.03+arr(0,-s*.035,.02)
        if fi: f=lambda P:su(.012,cone(P,w-d*.05,w,.029,.031),ell(P,w+d*.03,(.046,.042,.038)),cone(P,w+d*.035+arr(0,-s*.034,-.012),w+d*.062+arr(0,-s*.008,-.018),.014,.012))
        else: f=lambda P:su(.015,cone(P,w-d*.05,w,.029,.031),cone(P,w,w+d*.075,.034,.022,(1,1,.8)),cone(P,w,th,.016,.013))
        ARMS[b.name].append(solid(f,w-.13,w+.13,SK,b,.005))
    if into: return b
    solid(lambda P:cone(P,(.045,0,.415),(.07,0,.595),.05,.048),(-.05,-.1,.33),(.2,.1,.66),SK,b)
    hd=empty((.075,0,.585),0,b); hd.rotation_euler=head; HEADS[b.name]=hd
    def hf(P):
        g=su(.05,ell(P,(.015,0,.135),(.118,.105,.128)),ell(P,(.05,0,.065),(.075,.072,.07))); g=su(.018,g,ell(P,(.137,0,.105),(.022,.015,.02)))
        for s in(-1,1): g=su(.008,g,ell(P,(0,s*.108,.105),(.024,.012,.032)))
        return g
    solid(hf,(-.16,-.15,-.03),(.2,.15,.3),SK,hd,.005)
    if not M and not glasses:
        for s in(-1,1): solid(lambda P:ell(P,(.121,s*.042,.135),(.008,.0095,.013)),(.1,s*.042-.02,.11),(.14,s*.042+.02,.16),mat('#2a2220',.3),hd,.002)
    if not M: tube([(.126,-.026,.072),(.133,0,.063),(.126,.026,.072)],.0035,mat('#9c5a4c',.6),hd)
    if glasses:
        g=mat('#1f1d1f',.2)
        for s in(-1,1): solid(lambda P:ell(P,(.124,s*.045,.135),(.014,.036,.028)),(.09,s*.045-.05,.09),(.15,s*.045+.05,.18),g,hd,.003); tube([(.115,s*.075,.14),(.06,s*.112,.14),(0,s*.118,.135)],.005,g,hd)
        tube([(.134,-.02,.142),(.137,0,.145),(.134,.02,.142)],.005,g,hd)
    def ha(P):
        g=ell(P,(.002,0,.155),(.137,.127,.135))
        if style=='bob': g=su(.04,g,cone(P,(-.045,-.055,.12),(-.045,.055,.12),.095,.095),cone(P,(-.04,-.06,.045),(-.04,.06,.045),.078,.078))
        elif style=='bun': g=su(.02,su(.03,g,ell(P,(-.045,0,.10),(.09,.1,.1))),ell(P,(-.09,0,.285),(.062,.062,.058)))
        elif style=='long': g=su(.05,g,cone(P,(-.07,-.05,.10),(-.095,-.05,-.13),.08,.055),cone(P,(-.07,.05,.10),(-.095,.05,-.13),.08,.055))
        elif style=='curly':
            g=ell(P,(-.02,0,.17),(.165,.165,.155))+.009*np.sin(P[...,0]*75)*np.sin(P[...,1]*75)*np.sin(P[...,2]*75)
        else: g=su(.03,g,ell(P,(-.045,0,.10),(.09,.1,.1)))
        return ss(g,su(.02,cone(P,(.13,-.03,.085),(.13,.03,.085),.098,.098),ell(P,(.10,0,-.03),(.10,.2 if style!='long' else .09,.09))),.015)
    solid(ha,(-.25,-.22,-.24),(.2,.22,.38),H,hd,.0055)
    return b

def slab(rx,ry,m,m2,n=2.8,h=.16):
    """rounded island; top at z=0"""
    import bmesh
    N=160; pts=[]
    for i in range(N):
        a=2*math.pi*i/N; c,s=math.cos(a),math.sin(a); pts.append((rx*math.copysign(abs(c)**(2/n),c),ry*math.copysign(abs(s)**(2/n),s)))
    for z0,z1,k,mm in((-h,-.045,.995,m2),(-.045,0,1,m)):
        v=[(x*k,y*k,z) for z in(z0,z1) for x,y in pts]; f=[tuple(range(N))[::-1],tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)]
        me=bpy.data.meshes.new('i'); me.from_pydata(v,[],f); o=add(me,mm); b=o.modifiers.new('b','BEVEL'); b.width=.018; b.segments=3; b.limit_method='ANGLE'; b.harden_normals=True
def flat(fn,lo,hi,z,m,h=.012,t=.012):
    """thin decal from a 2-D distance function"""
    solid(lambda P:np.maximum(fn(P[...,:2]),np.abs(P[...,2]-z)-t),(*lo,z-.04),(*hi,z+.04),m,None,h)
def poly(Q,pts):
    d=None
    for a,b in zip(pts[:-1],pts[1:]):
        a,b=arr(*a),arr(*b); ab=b-a; t=np.clip(((Q-a)@ab)/(ab@ab),0,1); e=np.linalg.norm(Q-a-t[...,None]*ab,axis=-1); d=e if d is None else np.minimum(d,e)
    return d
def bez(a,b,c,n=16): return [tuple(arr(*a)*(1-t)**2+arr(*b)*2*t*(1-t)+arr(*c)*t*t) for t in np.linspace(0,1,n)]
def tree(x,y,s,col,seed=0,trunk=True):
    r=np.random.default_rng(seed); e=empty((x,y,0)); e.scale=(s,)*3
    cyl((0,0,0),(0,0,.6),.05,mat('#a67a54',.8),e,.035)
    c=[((r.random(3)-.5)*arr(.42,.42,.3)+arr(0,0,.86),.2+.08*r.random()) for _ in range(6)]
    solid(lambda P:su(.05,*[np.linalg.norm(P-q,axis=-1)-R for q,R in c]),(-.6,-.6,.35),(.6,.6,1.45),mat(col,.9,.3,25),e,.015)
def flower(x,y,c,s=1):
    e=empty((x,y,0),x*7); e.scale=(s,)*3; cyl((0,0,0),(0,0,.10),.006,mat('#6f8f63',.8),e)
    for i in range(5): a=i*1.2566; solid(lambda P:ell(P,(math.cos(a)*.022,math.sin(a)*.022,.105),(.02,.02,.01)),(-.05,-.05,.08),(.05,.05,.13),mat(c,.7),e,.005)
    solid(lambda P:ell(P,(0,0,.112),(.012,.012,.01)),(-.03,-.03,.09),(.03,.03,.14),mat('#e6b84f',.7),e,.004)
def talk_bubble(x,y,z,side,az,m='#fdfbf7'):
    """speech bubble turned to a camera at az; side = where the tail points (-1 left, 1 right)"""
    e=empty((x,y,z),math.radians(az)); mm=mat(m,.6)
    def f(P):
        q=np.abs(P)-arr(.21,.02,.15)+arr(.09,.0,.09); d=np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.09
        d=np.maximum(d,np.abs(P[...,1])-.03); t=np.maximum(cone(P,(side*.07,0,-.12),(side*.15,0,-.235),.055,.008),np.abs(P[...,1])-.03)
        return su(.02,d,t)
    solid(f,(-.3,-.06,-.28),(.3,.06,.22),mm,e,.006); return e
def stage(W,S,az,el=25,tz=.62,dist=16.6,lens=87,tx=0):
    bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.161)); bpy.context.object.is_shadow_catcher=True
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,.97,.95,1); bg.inputs[1].default_value=.58
    for loc,tgt,size,pw,c in(((-4.5,-4.5,6.5),(0,0,.5),2.4,470,(1,.95,.89)),((6,-5,3.5),(0,0,.8),5,130,(.9,.95,1))):
        l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=pw; l.color=c; o=bpy.data.objects.new('a',l); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    az,el=math.radians(az),math.radians(el); v=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))
    cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); col.objects.link(cam); sc.camera=cam; cd.lens=lens
    cam.location=Vector((tx,0,tz))+v*dist; cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
    sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=S; cy.use_denoising=True; cy.max_bounces=6; cy.transparent_max_bounces=16; cy.adaptive_threshold=.02
    sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'
    sc.render.resolution_x=W; sc.render.resolution_y=round(W*.6); sc.render.image_settings.color_mode='RGBA'
def finish(out,W,S,*a,**k):
    stage(W,S,*a,**k); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
    if len(sys.argv)>4: bpy.ops.wm.save_as_mainfile(filepath=sys.argv[4])
