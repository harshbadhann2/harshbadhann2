"""Block engine: every scene on the profile is made of the same rounded blocks.
Runs on Blender's Python module (pip install bpy). One mesh holds all blocks and is rewritten each frame."""
import bpy, numpy as np, math, os, time
from mathutils import Vector

HEX = dict(marigold='#FFAE00', rani='#E3125E', green='#17A768', indigo='#3B3F9E', deep='#23264F',
           slate='#59607C', bone='#EFE9DD', ink='#15182B', sky='#4C7DFF', red='#E5342B')

def lin(h):
    h = HEX.get(h, h).lstrip('#')
    c = np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])
    return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)

def ease(t):
    t = np.clip(t, 0, 1); return t*t*t*(t*(t*6-15)+10)

def back(t, s=1.4):
    t = np.clip(t, 0, 1); u = t-1; return 1+(s+1)*u**3+s*u**2

def template(n=2):
    """Unit rounded box: signs (which corner) + bevel direction per vertex, and faces."""
    ang = np.linspace(0, math.pi/2, n+1)
    signs, dirs, idx = [], [], {}
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                for i in range(n+1):
                    for j in range(n+1):
                        a, b = ang[i], ang[j]
                        # patch over the octant that stays regular at the box faces
                        v = np.array([math.tan(a) if i < n else 1e6, math.tan(b) if j < n else 1e6, 1.0])
                        d = np.array([math.cos(a)*math.cos(b), math.sin(a)*math.cos(b), math.sin(b)])
                        signs.append((sx, sy, sz)); dirs.append(d*np.array([sx, sy, sz]))
                        idx[(sx, sy, sz, i, j)] = len(signs)-1
    F = []
    def add(f, s):
        F.append(f if s > 0 else f[::-1])
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                s = sx*sy*sz
                for i in range(n):
                    for j in range(n):
                        q = [idx[(sx, sy, sz, i, j)], idx[(sx, sy, sz, i+1, j)], idx[(sx, sy, sz, i+1, j+1)], idx[(sx, sy, sz, i, j+1)]]
                        add(q, s)
    # edges along z (j=0 rows), between sz=-1 and 1
    for sx in (-1, 1):
        for sy in (-1, 1):
            for i in range(n):
                q = [idx[(sx, sy, -1, i, 0)], idx[(sx, sy, -1, i+1, 0)], idx[(sx, sy, 1, i+1, 0)], idx[(sx, sy, 1, i, 0)]]
                add(q, sx*sy)
    # edges along y (i=0), between sy
    for sx in (-1, 1):
        for sz in (-1, 1):
            for j in range(n):
                q = [idx[(sx, -1, sz, 0, j)], idx[(sx, 1, sz, 0, j)], idx[(sx, 1, sz, 0, j+1)], idx[(sx, -1, sz, 0, j+1)]]
                add(q, sx*sz)
    # edges along x (i=n), between sx
    for sy in (-1, 1):
        for sz in (-1, 1):
            for j in range(n):
                q = [idx[(-1, sy, sz, n, j)], idx[(-1, sy, sz, n, j+1)], idx[(1, sy, sz, n, j+1)], idx[(1, sy, sz, n, j)]]
                add(q, sy*sz)
    # faces
    for s in (-1, 1):
        add([idx[(s, -1, -1, 0, 0)], idx[(s, 1, -1, 0, 0)], idx[(s, 1, 1, 0, 0)], idx[(s, -1, 1, 0, 0)]], s)
        add([idx[(-1, s, -1, n, 0)], idx[(-1, s, 1, n, 0)], idx[(1, s, 1, n, 0)], idx[(1, s, -1, n, 0)]], s)
        add([idx[(-1, -1, s, 0, n)], idx[(1, -1, s, 0, n)], idx[(1, 1, s, 0, n)], idx[(-1, 1, s, 0, n)]], s)
    return np.array(signs, float), np.array(dirs, float), np.array(F, int)

class Blocks:
    def __init__(self, count, mat, bevel=.06, seg=2, name='blocks'):
        self.n = count; self.bevel = bevel
        self.S, self.D, F = template(seg); m = len(self.S); self.m = m
        me = bpy.data.meshes.new(name); self.me = me
        faces = (F[None] + (np.arange(count)*m)[:, None, None]).reshape(-1, 4)
        me.vertices.add(count*m); me.loops.add(faces.size); me.polygons.add(len(faces))
        me.loops.foreach_set('vertex_index', faces.ravel().astype(np.int32))
        me.polygons.foreach_set('loop_start', np.arange(0, faces.size, 4, dtype=np.int32))
        self.faces = faces
        me.update(calc_edges=True)
        me.polygons.foreach_set('use_smooth', np.ones(len(faces), bool))
        self.col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        self.nor = me.attributes.new('Nrm', 'FLOAT_VECTOR', 'POINT')
        self.ob = bpy.data.objects.new(name, me); me.materials.append(mat)
        bpy.context.collection.objects.link(self.ob)
    def set(self, pos, half, col, glow=None, rot=None):
        """pos (n,3), half (n,3), col (n,3) linear, glow (n,), rot (n,3,3)"""
        n = self.n; half = np.broadcast_to(np.asarray(half, float), (n, 3))
        b = np.minimum(self.bevel, half.min(1)*.98)[:, None, None]
        v = self.S[None]*(half[:, None]-b) + self.D[None]*b
        nr = np.broadcast_to(self.D[None], v.shape)
        if rot is not None:
            v = np.einsum('nij,nmj->nmi', rot, v); nr = np.einsum('nij,nmj->nmi', rot, nr)
        v = v + np.asarray(pos, float)[:, None]
        self.me.vertices.foreach_set('co', v.astype(np.float32).ravel())
        c = np.ones((n, self.m, 4), np.float32); c[..., :3] = np.asarray(col)[:, None]
        c[..., 3] = (np.zeros(n) if glow is None else np.asarray(glow))[:, None]
        self.col.data.foreach_set('color', c.ravel())
        self.nor.data.foreach_set('vector', nr.astype(np.float32).ravel())
        self.me.update()

def rotz(a):
    a = np.atleast_1d(a); c, s, o, z = np.cos(a), np.sin(a), np.ones_like(a), np.zeros_like(a)
    return np.stack([np.stack([c, -s, z], -1), np.stack([s, c, z], -1), np.stack([z, z, o], -1)], -2)
def rotx(a):
    a = np.atleast_1d(a); c, s, o, z = np.cos(a), np.sin(a), np.ones_like(a), np.zeros_like(a)
    return np.stack([np.stack([o, z, z], -1), np.stack([z, c, -s], -1), np.stack([z, s, c], -1)], -2)
def roty(a):
    a = np.atleast_1d(a); c, s, o, z = np.cos(a), np.sin(a), np.ones_like(a), np.zeros_like(a)
    return np.stack([np.stack([c, z, s], -1), np.stack([z, o, z], -1), np.stack([-s, z, c], -1)], -2)

def block_mat(rough=.38, coat=.25, name='block'):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes
    p = N['Principled BSDF']; a = N.new('ShaderNodeVertexColor'); a.layer_name = 'Col'
    r = N.new('ShaderNodeAttribute'); r.attribute_name = 'Nrm'
    nt.links.new(a.outputs['Color'], p.inputs['Base Color']); nt.links.new(r.outputs['Vector'], p.inputs['Normal'])
    nt.links.new(a.outputs['Color'], p.inputs['Emission Color']); nt.links.new(a.outputs['Alpha'], p.inputs['Emission Strength'])
    p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat
    p.inputs['Coat Roughness'].default_value = .18
    return m

def flat_mat(color, rough=.5, emit=0, name='flat', alpha=1, trans=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']
    c = (*lin(color), 1); p.inputs['Base Color'].default_value = c; p.inputs['Roughness'].default_value = rough
    p.inputs['Emission Color'].default_value = c; p.inputs['Emission Strength'].default_value = emit
    p.inputs['Alpha'].default_value = alpha; p.inputs['Transmission Weight'].default_value = trans
    return m

def area(loc, target, size, power, color=(1, 1, 1)):
    d = bpy.data.lights.new('area', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = size; d.energy = power; d.color = color
    o = bpy.data.objects.new('area', d); o.location = loc
    o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o); return o

def text(s, size, loc, mat, font, rot=(0, 0, 0), depth=.06, align='CENTER', valign='CENTER'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = depth; c.bevel_depth = size*.012
    c.align_x = align; c.align_y = valign
    c.font = next((f for f in bpy.data.fonts if bpy.path.abspath(f.filepath) == font), None) or bpy.data.fonts.load(font)
    o = bpy.data.objects.new('t', c); o.location = loc; o.rotation_euler = rot; c.materials.append(mat)
    bpy.context.collection.objects.link(o); return o

def setup(w, h, spp=4, world=.62, shadow=False, exposure=0):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
    s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = False
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'
    c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 4; c.transparent_max_bounces = 6
    c.caustics_reflective = c.caustics_refractive = False; c.seed = 7; c.sample_clamp_indirect = 4
    s.render.use_persistent_data = True; s.render.threads_mode = 'AUTO'
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    s.render.film_transparent = True; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'
    s.render.image_settings.compression = 15
    s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; s.view_settings.exposure = exposure
    wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True
    wd.node_tree.nodes['Background'].inputs[0].default_value = (.82, .88, 1, 1); wd.node_tree.nodes['Background'].inputs[1].default_value = world
    if shadow:
        bpy.ops.mesh.primitive_plane_add(size=400); p = bpy.context.object; p.is_shadow_catcher = True
    cam = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cam); bpy.context.collection.objects.link(co); s.camera = co
    return s, co

def aim(co, target, dist, yaw, pitch, lens=60, shift=(0, 0)):
    """yaw/pitch in degrees around target; yaw 0 looks along +y"""
    y, p = math.radians(yaw), math.radians(pitch); t = Vector(target)
    co.location = t + Vector((math.sin(y)*math.cos(p), -math.cos(y)*math.cos(p), math.sin(p)))*dist
    co.rotation_euler = (t-co.location).to_track_quat('-Z', 'Y').to_euler(); co.data.lens = lens
    co.data.shift_x, co.data.shift_y = shift

def render(path):
    s = bpy.context.scene; s.render.filepath = path; t = time.time()
    fd = os.dup(1); nul = os.open(os.devnull, os.O_WRONLY); os.dup2(nul, 1)
    try: bpy.ops.render.render(write_still=True)
    finally: os.dup2(fd, 1); os.close(fd); os.close(nul)
    return time.time()-t

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'MartianMono_800ExtraBold.ttf')

def studio(scale=1):
    area((-16*scale, -10*scale, 24*scale), (0, 0, 0), (14*scale, 14*scale), 5200*scale**2, (1, .95, .88))
    area((22*scale, 6*scale, 14*scale), (0, 0, 0), (10*scale, 16*scale), 1900*scale**2, (.75, .82, 1))

def tray(x, y, w, d, h=.2, color='#2A2E57', bevel=.18):
    t = Blocks(1, block_mat(.5, .1, 'tray'), bevel=min(bevel, h/2*.98), seg=3, name='tray')
    t.set(np.array([[x, y, h/2]]), np.array([[w/2, d/2, h/2]]), lin(color)[None]); return t

def run(frame, build, nf):
    """CLI: scene.py <outdir> all|0,10,20  (env W, H, SPP)"""
    import sys
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); every = sys.argv[2] == 'all'
    fr = range(nf) if every else [int(x) for x in sys.argv[2].split(',')]
    sc = build()
    for f in fr:
        fn = f'{out}/{f:04d}.png'
        if every and os.path.exists(fn): continue
        frame(f/nf, sc); print(f'\n@@ {f}/{nf} {render(fn):.1f}s', flush=True)

def envsize(w, h):
    k = float(os.environ.get('K', 1)); return int(w*k), int(h*k), int(os.environ.get('SPP', 4))
