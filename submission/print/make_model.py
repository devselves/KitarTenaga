"""Tabletop display model of a shared digester. All sizes in mm.
Run: uv run --no-project --with numpy --with trimesh --with shapely --with manifold3d --with mapbox_earcut --with matplotlib --with fonttools --with brotli --with networkx --with scipy python make_model.py
Not gas-tight. Display only."""
import json, math, tempfile
from pathlib import Path
import numpy as np, trimesh
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from shapely import affinity
from fontTools.ttLib import TTFont
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from trimesh.creation import cylinder, box, extrude_polygon, revolve

HERE = Path(__file__).parent; OUT = HERE / 'stl'; OUT.mkdir(exist_ok=True)
TANK = (38, 9); BINS = [(-64, 40), (-70, 6), (-64, -28)]; FIT = .4      # FIT = gap between parts
R, WALL, H, FLOOR = 40, 3, 60, 2

def solid(points): return revolve(np.array(points, float), sections=128)       # profile of (radius, z)
def at(m, x=0, y=0, z=0): m = m.copy(); m.apply_translation((x, y, z)); return m
def slab(poly, h, z=0): return at(trimesh.util.concatenate([extrude_polygon(p, h) for p in getattr(poly, 'geoms', [poly])]), z=z)
def cut(a, *b): return trimesh.boolean.difference([a, *b], engine='manifold')
def join(*a): return trimesh.boolean.union(a, engine='manifold')

# The front quarter is cut away so people can see inside.
wedge = slab(Polygon([(0, 0)] + [(90 * math.cos(math.radians(a)), 90 * math.sin(math.radians(a))) for a in range(-135, -44, 5)]), 200, -50)

tank = solid([(0, 0), (R, 0), (R, H), (R - WALL, H), (R - WALL, H + 2), (R - 4.8, H + 2), (R - 4.8, H - 2), (R - WALL, H - 4), (R - WALL, FLOOR), (0, FLOOR)])
tank = cut(tank, at(wedge, z=50 + FLOOR))
roof = solid([(0, 27), (11.8, 27), (34.4, 4.4), (34.4, 2.4), (R - 2.7, 2.4), (R - 2.7, 0), (R, 0), (R, 3), (10, 33), (0, 33)])
slot = box((8 + FIT, 4 + FIT, 20)); slot.apply_translation((0, 0, 33))
cap = solid([(0, 20), (14, 20), (14, 60), (0, 60)])                          # keep the top whole to hold the flame
roof = cut(roof, cut(wedge, cap), slot)

# Waste layers: 56% green, 29% mint, 15% teal, as in the app.
r, total = R - 4.8 - FIT, 44                                                # must pass the tank's top rim
layers, z = {}, FLOOR
for name, share in (('green', .56), ('mint', .29), ('teal', .15)):
    h = round(total * share, 1); layers[name] = (cylinder(radius=r, height=h, sections=128), z + h / 2, h); z += h

# Flame traced from the approved app.
S = .12; px = json.loads((HERE / 'flame.json').read_text())
shape = {k: affinity.translate(affinity.scale(Polygon(v).buffer(0), S, -S, origin=(0, 0)), -195 * S, 486.3 * S) for k, v in px.items()}
tab = Polygon([(-4, -5.5), (4, -5.5), (4, 3), (-4, 3)])
flame = {'dark': slab(unary_union([shape['A'], tab]), 4), 'teal': slab(shape['B'].buffer(-.15), 1.2), 'mint': slab(shape['M'].buffer(-.1), 1.2)}

bin_body = cut(at(box((18, 18, 24)), z=12), at(box((14.8, 14.8, 24)), z=13.6))
fills = {'half': 10, 'full': 19, 'over': 26}

# Base: raised name and paths, shallow seats for the tank and bins.
font = TTFont(HERE.parent / 'app/fonts/grotesk.woff2'); font.flavor = None; ttf = Path(tempfile.mkdtemp()) / 'font.ttf'; font.save(ttf)
path = TextPath((0, 0), 'KITAR TENAGA', size=13, prop=FontProperties(fname=str(ttf))); ttf.unlink()
text = None
for ring in path.to_polygons():
    p = Polygon(ring).buffer(0); text = p if text is None else text.symmetric_difference(p)
b = text.bounds; text = affinity.translate(text, -(b[0] + b[2]) / 2, -52 - b[1])
plate = Polygon([(-75, -50), (75, -50), (75, 50), (-75, 50)]).buffer(10)
seats = [Point(TANK).buffer(R + FIT, 64)] + [Polygon([(x - 9.3, y - 9.3), (x + 9.3, y - 9.3), (x + 9.3, y + 9.3), (x - 9.3, y + 9.3)]) for x, y in BINS]
paths = unary_union([LineString([c, TANK]).buffer(2.5) for c in BINS]).difference(unary_union(seats))
base = join(slab(plate, 5), slab(unary_union([text, paths]), 2.2, 4))
base = cut(base, *[slab(s, 10, 3.8) for s in seats])

parts = {'01-base-dark': base, '02-tank-dark': tank, '03-roof-dark': roof}
for i, (n, (m, _, h)) in enumerate(layers.items(), 4): parts[f'0{i}-layer-{n}'] = at(m, z=h / 2)
parts['07-flame-dark'] = flame['dark']; parts['08-flame-teal'] = flame['teal']; parts['09-flame-mint'] = flame['mint']
parts['10-bin-dark-print-3'] = bin_body
for n, h in fills.items(): parts[f'11-fill-{n}-' + ('orange' if n == 'over' else 'green')] = at(box((14.8 - FIT, 14.8 - FIT, h)), z=h / 2)

# Assembled copy, used for the picture and to prove the parts do not collide.
C = dict(dark='#24443D', green='#6FD08C', mint='#C4EFD1', teal='#3FA79C', orange='#FF9A4D')
def stand(m, front): m = m.copy(); m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, (1, 0, 0))); return at(m, TANK[0], TANK[1] + front, 3.8 + H + 33)
half = lambda z: at(box((300, 300, 50)), z=z)
asm = [('base', cut(base, half(30.02)), 'dark'), ('name and paths', cut(base, half(-19.98)), 'mint'), ('tank', at(tank, *TANK, 3.8), 'dark'), ('roof', at(roof, *TANK, 3.8 + H), 'dark')]
asm += [('layer ' + n, at(m, *TANK, 3.8 + zc), n) for n, (m, zc, _) in layers.items()]
asm += [('flame dark', stand(flame['dark'], 2), 'dark'), ('flame teal', stand(flame['teal'], -2), 'teal'), ('flame mint', stand(flame['mint'], -3.2), 'mint')]
for (x, y), (n, h) in zip(BINS, fills.items()):
    asm += [('bin ' + n, at(bin_body, x, y, 3.8), 'dark'), ('fill ' + n, at(box((14.4, 14.4, h)), x, y, 3.8 + 1.6 + h / 2), 'orange' if n == 'over' else 'green')]

if __name__ == '__main__':
    bad = 0
    for n, (m, zc, h) in layers.items():                                     # drop each layer in from above
        v = trimesh.boolean.intersection([tank, at(cylinder(radius=r, height=100, sections=128), z=zc - h / 2 + 50.01)], engine='manifold').volume
        if v > .5: bad += 1; print(f'CANNOT INSERT layer {n}: {v:.1f} mm3')
    for n, m in parts.items():
        m = at(m, z=-m.bounds[0][2]); m.export(OUT / f'{n}.stl'); e = m.extents; ok = m.is_watertight and m.volume > 0 and max(e[:2]) <= 175; bad += not ok
        print(f'{n:28s} {e[0]:6.1f} x {e[1]:6.1f} x {e[2]:5.1f}  {m.volume / 1000:6.1f} cm3  pieces {len(m.split())}  {"ok" if ok else "PROBLEM"}')
    for i in range(len(asm)):
        for j in range(i):
            if (asm[i][1].bounds[0] < asm[j][1].bounds[1]).all() and (asm[i][1].bounds[1] > asm[j][1].bounds[0]).all():
                v = trimesh.boolean.intersection([asm[i][1], asm[j][1]], engine='manifold').volume
                if v > .5: bad += 1; print(f'COLLISION {asm[i][0]} with {asm[j][0]}: {v:.1f} mm3')
    all_ = trimesh.util.concatenate([m for _, m, _ in asm]); print('assembled', all_.extents.round(0), 'problems', bad)
