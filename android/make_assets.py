# Builds the app's copy of the game: python3 android/make_assets.py [starship-cadet.html] [three.min.js]
# The game file is not changed. Two things differ in the copy: the 3D library is read from inside the app (no internet
# needed), and "Download my save" hands the file to the phone (a web page's download link does nothing inside an app).
import sys, os, re, shutil
here = os.path.dirname(os.path.abspath(__file__))
game = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '..', 'starship-cadet.html')
three = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, 'three.min.js')
out = os.path.join(here, 'app', 'src', 'main', 'assets'); os.makedirs(out, exist_ok=True)
s = open(game, encoding='utf-8').read()
CDN = '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"'
assert s.count(CDN) == 1, 'the 3D library tag was not found once'
BRIDGE = '''<script>/* Android app only (not in the repo's game): a download link with a file made in the page goes to the phone's "save as" */
(function () { if (!window.CadetApp) return; var click = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () { var a = this;
    if (a.download && /^blob:/.test(a.href)) { fetch(a.href).then(function (r) { return r.text(); }).then(function (t) { window.CadetApp.saveFile(a.download, t); }); return; }
    return click.apply(a, arguments); }; })();
</script>'''
s = s.replace(CDN, BRIDGE + '<script src="three.min.js"')
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(s)
shutil.copy(three, os.path.join(out, 'three.min.js'))
m = re.search(r"GAME_BUILD\s*=\s*'([^']+)'", s)
print('assets written; game build', m.group(1) if m else '?')
