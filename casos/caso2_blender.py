#!/usr/bin/env python3
"""Caso 2 — render do Blender na GPU do Colab (headless, Cycles na GPU).

Baixa o Blender oficial, monta uma cena por código (sala com mesa e balcão de café, câmera passando)
e renderiza QUADROS quadros em 1280x720; junta em /content/render/cafe.mp4.
Uso no Colab:  !python caso2_blender.py [quadros] [amostras]
"""
import json, pathlib, subprocess, sys, textwrap, time

QUADROS = int(sys.argv[1]) if len(sys.argv) > 1 else 48
AMOSTRAS = int(sys.argv[2]) if len(sys.argv) > 2 else 64
VERSAO = "4.2.3"
PASTA = pathlib.Path("/content/blender")
OUT = pathlib.Path("/content/render")
OUT.mkdir(parents=True, exist_ok=True)

bin_ = PASTA / f"blender-{VERSAO}-linux-x64" / "blender"
if not bin_.exists():
    PASTA.mkdir(parents=True, exist_ok=True)
    url = f"https://download.blender.org/release/Blender{VERSAO.rsplit('.', 1)[0]}/blender-{VERSAO}-linux-x64.tar.xz"
    subprocess.run(f"apt-get -qq install -y libxi6 libxkbcommon0 libsm6 libgl1 libxrender1 libxxf86vm1 libxfixes3 > /dev/null; "
                   f"wget -q {url} -O /content/b.tar.xz && tar -xf /content/b.tar.xz -C {PASTA}", shell=True, check=True)

cena = textwrap.dedent(f'''
import bpy, math
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = "CYCLES"
p = bpy.context.preferences.addons["cycles"].preferences
for tipo in ("OPTIX", "CUDA"):
    try:
        p.compute_device_type = tipo
        p.get_devices()
        if any(d.type == tipo for d in p.devices):
            break
    except TypeError:
        pass
for d in p.devices:
    d.use = d.type != "CPU"
s.cycles.device = "GPU"
s.cycles.samples = {AMOSTRAS}
s.cycles.use_denoising = True
s.render.resolution_x, s.render.resolution_y = 1280, 720
s.frame_start, s.frame_end = 1, {QUADROS}
s.render.image_settings.file_format = "PNG"
s.render.filepath = "{OUT}/q_"

def mat(nome, cor, rug=0.5):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*cor, 1); b.inputs["Roughness"].default_value = rug
    return m

def caixa(nome, loc, esc, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object
    o.name = nome; o.scale = esc; o.data.materials.append(m); return o

piso, parede = mat("piso", (0.55, 0.38, 0.24), 0.4), mat("parede", (0.92, 0.9, 0.85))
madeira, metal = mat("madeira", (0.35, 0.2, 0.1), 0.35), mat("metal", (0.8, 0.8, 0.82), 0.2)
amarelo = mat("amarelo", (0.98, 0.8, 0.08), 0.3)
caixa("piso", (0, 0, -0.05), (6, 5, 0.05), piso)
caixa("fundo", (0, 5, 1.5), (6, 0.05, 1.5), parede)
caixa("lado", (-6, 0, 1.5), (0.05, 5, 1.5), parede)
caixa("balcao", (-2.5, 3.6, 0.55), (2.5, 0.6, 0.55), madeira)
caixa("tampo", (-2.5, 3.6, 1.12), (2.6, 0.7, 0.03), metal)
caixa("maquina", (-3.5, 3.6, 1.45), (0.4, 0.35, 0.3), metal)
for i, (x, y) in enumerate([(1.5, 0.5), (3.5, 2.0), (1.0, -2.5), (3.8, -1.5)]):
    caixa(f"mesa{{i}}", (x, y, 0.75), (0.5, 0.5, 0.03), madeira)
    caixa(f"pe{{i}}", (x, y, 0.37), (0.05, 0.05, 0.37), metal)
    caixa(f"xicara{{i}}", (x, y, 0.83), (0.06, 0.06, 0.05), amarelo)
bpy.ops.object.light_add(type="AREA", location=(0, 0, 3.2)); l = bpy.context.object
l.data.energy = 1500; l.data.size = 6
bpy.ops.object.light_add(type="SUN", location=(5, -5, 6)); bpy.context.object.data.energy = 3
w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.6, 0.7, 0.9, 1)
bpy.ops.object.camera_add(); cam = bpy.context.object; s.camera = cam
cam.data.lens = 24
alvo = bpy.data.objects.new("alvo", None); s.collection.objects.link(alvo); alvo.location = (0, 1.5, 0.8)
c = cam.constraints.new("TRACK_TO"); c.target = alvo
for f, ang in ((1, -0.9), ({QUADROS}, 0.2)):
    cam.location = (9 * math.sin(ang), -9 * math.cos(ang) + 1.5, 4.5 - 1.5 * (f > 1))
    cam.keyframe_insert("location", frame=f)
bpy.ops.render.render(animation=True)
print("DISPOSITIVOS", [d.name for d in p.devices if d.use], p.compute_device_type)
''')
(OUT / "cena.py").write_text(cena)
t0 = time.time()
r = subprocess.run([str(bin_), "-b", "--python", str(OUT / "cena.py")], capture_output=True, text=True)
render = time.time() - t0
disp = [l for l in r.stdout.splitlines() if l.startswith("DISPOSITIVOS")]
print(disp[0] if disp else r.stdout[-2000:] + r.stderr[-2000:])
subprocess.run(f"ffmpeg -loglevel error -y -framerate 24 -i {OUT}/q_%04d.png -c:v libx264 -pix_fmt yuv420p {OUT}/cafe.mp4",
               shell=True, check=True)
gpu = subprocess.run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()
print(json.dumps({"caso": "blender", "gpu": gpu, "blender": VERSAO, "quadros": QUADROS, "amostras": AMOSTRAS,
                  "render_s": round(render, 1), "s_por_quadro": round(render / QUADROS, 2),
                  "video": str(OUT / "cafe.mp4")}, ensure_ascii=False))
