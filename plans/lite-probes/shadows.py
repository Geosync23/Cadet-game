# Picture set S1 (plans/lite-plan.md 4.3 and 6.3): the shadow options, side by side, for the owner to choose from.
# For each scene and each option: the game at phone size (390 x 844 on a 3x screen), the option switched on in the
# running page (a trial, nothing in the build), a picture. Counts beside each: drawing commands in the whole picture.
#   CADET_WORK=... CADET_CHROME=/opt/pw-browsers/chromium python3 plans/lite-probes/shadows.py BUILD.html OUTDIR [GAME_DIR]
# GAME_DIR holds cadet_test.py and perf_check.py (default: the folder of BUILD.html). One at a time, never beside a round.
import sys, os, json, pathlib
BUILD = sys.argv[1]; OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
GD = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else pathlib.Path(BUILD).resolve().parent)
exec((GD / 'cadet_test.py').read_text().split("a, shots = run(")[0].replace('__file__', repr(str(GD / 'cadet_test.py'))))
from PIL import Image
pc = (GD / 'perf_check.py').read_text()
SCENE_JS = pc.split('SCENE_JS = r"""')[1].split('"""')[0]; GL_JS = pc.split('GL_JS = r"""')[1].split('"""')[0]
SCENES = [('dinner', {'name': 'Sunday dinner, the mess 18:30', 'day': 7, 'time': '18:30', 'deck': 3, 'room': r'^Mess'}),
          ('quiet', {'name': 'the junior common room, a quiet evening', 'day': 2, 'time': '20:10', 'deck': 4, 'room': r'^Junior common room$', 'cells': True})]
REMAT = "scene.traverse(o => { if (o.material) [].concat(o.material).forEach(m => m.needsUpdate = true); });"
# who counts as a person: the crowd's own meshes and every skinned body (found at run time by PEOPLE_JS)
PEOPLE_JS = r"""(() => { const P = new Set();
  for (const c of crowd.chunks) for (const k in c) { const v = c[k]; if (v && v.isObject3D) v.traverse(o => { if (o.isMesh) P.add(o); }); }
  scene.traverse(o => { if (o.isSkinnedMesh || o.isMesh && o.material && [].concat(o.material).some(m => m.skinning)) P.add(o); });
  for (const w of (typeof walkers !== 'undefined' ? walkers : [])) if (w.obj) w.obj.traverse(o => { if (o.isMesh) P.add(o); });
  window.__people = [...P]; return P.size; })()"""
NOCAST = "window.__people.forEach(o => { o.castShadow = false; });"
PATCH = r"""(() => { const g = new THREE.CircleGeometry(.34, 20), m = new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: .28, depthWrite: false });
  const spots = []; for (const a of DECK_CREW) if (a.shown !== false) spots.push([a.x, a.z]); spots.push([player.obj.position.x, player.obj.position.z]);
  for (const [x, z] of spots) { const d = new THREE.Mesh(g, m); d.rotation.x = -Math.PI / 2; d.position.set(x, .03, z); d.renderOrder = 2; scene.add(d); } return spots.length; })()"""
OPTS = [('a-today', None, "Today's shadows"),
        ('b-halfsize', "sun.shadow.mapSize.set(1024, 1024); if (sun.shadow.map) { sun.shadow.map.dispose(); sun.shadow.map = null; }", 'Half-size shadow picture'),
        ('c-plain', "renderer.shadowMap.type = THREE.PCFShadowMap; " + REMAT, 'Plain edges instead of soft'),
        ('d-everysecond', None, 'Redrawn every second picture (the same in a still)'),
        ('e-peoplenone', NOCAST, 'People cast no shadow'),
        ('f-patches', NOCAST + PATCH, 'People: a soft dark patch instead'),
        ('g-off', "renderer.shadowMap.enabled = false; " + REMAT, 'No shadows')]
if os.environ.get('ONLY'): OPTS = [o for o in OPTS if o[0][0] in os.environ['ONLY']]
CROP = (330, 1000, 330 + 585, 1000 + 780)                # a piece at true size (device pixels), the same in every picture
res = {}
with sync_playwright() as pw:
    for sname, sc in SCENES:
        for oname, js, label in OPTS:
            g = Game(pw, BUILD, w=390, h=844)
            # the harness opens at 1x: a 3x screen like a phone's (the game caps its sharpness itself)
            g.page.close(); g.page = g.b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=3)
            g.page.route(re.compile(r'.*three\.min\.js'), lambda r: r.fulfill(body=THREE, content_type='application/javascript'))
            g.page.add_init_script(INIT); g.page.goto('file://' + str(g.tmp) + '?nosave&debug')
            g.page.add_style_tag(content='#toast,.nf{opacity:0!important} #needFx,#devHu,#devTip,#needPop{display:none!important} *,*::before,*::after{transition:none!important;animation:none!important}')
            g.page.wait_for_function('window.__sc !== undefined', timeout=90000); g.ev(SKIP_SWITCH)
            r = g.page.evaluate(f"s => window.__sc(s)({json.dumps(sc)})", SCENE_JS)
            g.ev("camera.zoom = 1.5; camera.updateProjectionMatrix()"); g.step(90)
            n = g.ev(PEOPLE_JS)
            if js: g.ev(js)
            g.ev(GL_JS); g.step(3); g.ev("window.__gl = 0; window.__skip = false; window.__step(1, 1000 / 30)")
            info = g.ev("JSON.stringify({ gl: window.__gl, calls: renderer.info.render.calls, tris: renderer.info.render.triangles, crew: crowd.stats().people, pr: renderer.getPixelRatio(), map: sun.shadow.mapSize.x })")
            png = OUT / f'{sname}-{oname}.png'; g.page.screenshot(path=str(png))
            im = Image.open(png).convert('RGB'); im.save(OUT / f'{sname}-{oname}.jpg', quality=88); im.crop(CROP).save(OUT / f'{sname}-{oname}-close.jpg', quality=92); png.unlink()
            res[f'{sname}/{oname}'] = dict(json.loads(info), room=r.get('room'), people_meshes=n, label=label, size=im.size)
            print(sname, oname, res[f'{sname}/{oname}'], [e for e in g.errors if 'GPU stall' not in e][:2], flush=True); g.close()
json.dump(res, open(OUT / 'counts.json', 'w'), indent=1)
