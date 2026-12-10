#!/usr/bin/env python3
"""Baut aus dem Claude-Artefakt „JDBK Pausenzeit“ die App-Version für GitHub Pages.

Aufruf:  python3 tools/artefakt_zu_app.py <artefakt.html>
- fügt App-Kopfzeilen (Manifest, Icons) und Service-Worker + Update-Hinweis ein
- schreibt index.html ins Repo-Wurzelverzeichnis
- erhöht VERSION in sw.js und version.txt (nur wenn sich index.html geändert hat)
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEAD = '''<!-- App (PWA): Angaben für Desktop-Verknüpfung und „Zum Home-Bildschirm“ -->
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#00537c">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="JDBK Pausenzeit">
<meta name="application-name" content="JDBK Pausenzeit">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">
'''
UPD = '''
<!-- App: Service Worker + Update-Hinweis -->
<style>
#pzUpd{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:9999;max-width:min(560px,calc(100vw - 32px));background:#00537c;color:#fff;border-radius:18px;padding:16px 20px;box-shadow:0 10px 30px rgba(0,0,0,.25);font:500 18px/1.4 Barlow,system-ui,sans-serif;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
#pzUpd[hidden]{display:none}
#pzUpd button{min-height:52px;padding:0 18px;border-radius:12px;border:2px solid #fff;font:700 18px Barlow,system-ui,sans-serif;cursor:pointer}
#pzUpdGo{background:#fff;color:#00537c}#pzUpdLater{background:transparent;color:#fff}
</style>
<div id="pzUpd" role="alert" hidden><span style="flex:1 1 220px"><strong>Neue Version da.</strong> Bewertungen auf diesem Gerät bleiben erhalten.</span><button type="button" id="pzUpdGo">Jetzt aktualisieren</button><button type="button" id="pzUpdLater">Später</button></div>
<script>
(function(){
  if(!('serviceWorker' in navigator)||location.protocol==='file:')return;
  const bar=document.getElementById('pzUpd');let waiting=null,reloading=false;
  const offer=w=>{waiting=w;bar.hidden=false};
  document.getElementById('pzUpdGo').addEventListener('click',()=>{if(!waiting){location.reload();return}waiting.postMessage('SKIP_WAITING');setTimeout(()=>{if(!reloading)location.reload()},4000)});
  document.getElementById('pzUpdLater').addEventListener('click',()=>{bar.hidden=true;setTimeout(()=>{if(waiting)bar.hidden=false},30*60*1000)});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(reloading||!waiting)return;reloading=true;location.reload()});
  navigator.serviceWorker.register('sw.js').then(reg=>{
    if(reg.waiting&&navigator.serviceWorker.controller)offer(reg.waiting);
    reg.addEventListener('updatefound',()=>{const nw=reg.installing;if(!nw)return;nw.addEventListener('statechange',()=>{if(nw.state==='installed'&&navigator.serviceWorker.controller)offer(nw)})});
    const check=()=>reg.update().catch(()=>{});
    setInterval(check,60*60*1000);
    document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')check()});
  }).catch(()=>{});
})();
</script>
</body>'''

def main():
    src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
    if 'manifest.webmanifest' in src or 'id="pzUpd"' in src:
        sys.exit('Fehler: Eingabe enthält schon App-Teile – bitte das reine Artefakt-HTML übergeben.')
    if src.count('<title>') != 1 or src.count('</body>') != 1:
        sys.exit('Fehler: <title> oder </body> nicht genau einmal gefunden.')
    out = src.replace('<title>', HEAD + '<title>', 1).replace('</body>', UPD, 1)
    idx = ROOT / 'index.html'
    if idx.exists() and idx.read_text(encoding='utf-8') == out:
        print('Keine Änderung – Version bleibt.'); return
    idx.write_text(out, encoding='utf-8')
    sw = ROOT / 'sw.js'; s = sw.read_text(encoding='utf-8')
    m = re.search(r"const VERSION = 'v(\d+)';", s)
    n = int(m.group(1)) + 1
    sw.write_text(s.replace(m.group(0), f"const VERSION = 'v{n}';"), encoding='utf-8')
    (ROOT / 'version.txt').write_text(f'v{n}\n', encoding='utf-8')
    print(f'index.html aktualisiert, Version v{n}')

if __name__ == '__main__':
    main()
