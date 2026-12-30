"""Pack a JSON collection and its local images into an offline HTML file."""
import argparse
import base64
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
MIME = {'.png':'image/png', '.jpg':'image/jpeg', '.jpeg':'image/jpeg', '.webp':'image/webp'}

def uri(mime, data):
    return 'data:' + mime + ';base64,' + base64.b64encode(data).decode('ascii')

def safe_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')

def placeholder(app, number, label):
    color = app['accent']
    lines = ''.join(f'<ellipse cx="320" cy="710" rx="{44+8*i}" ry="{196+4*i}" transform="rotate({i*6+number*24} 320 710)" fill="none" stroke="{color}" stroke-width="2.5" opacity="{0.38+i/80}"/>' for i in range(30))
    image = f"""<svg xmlns="http://www.w3.org/2000/svg" width="640" height="1422" viewBox="0 0 640 1422">
    <rect width="640" height="1422" fill="#141722"/>
    <g font-family="sans-serif" text-anchor="middle" fill="#fff7ed">
    <text y="145" x="320" font-size="22" letter-spacing="7" fill="{color}">STUDY  /  {number:02}</text>
    <text y="316" x="320" font-size="67" font-weight="bold">{html.escape(label)}</text>{lines}
    <text y="1212" x="320" font-size="29">{html.escape(app['name'])}</text>
    <text y="1290" x="320" font-size="19" letter-spacing="6" fill="{color}">ANNUAL GALLERY</text></g></svg>"""
    return uri('image/svg+xml',image.encode())

def build(source, output):
    source = source.resolve()
    output = output.resolve()
    if output.suffix.lower() != '.html' or output.name == 'gallery.template.html':
        raise ValueError('Choose a separate .html output file')
    template = (ROOT/'gallery.template.html').read_text('utf-8')
    data = json.loads(source.read_text('utf-8-sig'))
    if not data.get('apps') or not re.fullmatch('[0-9]{4}',str(data['year'])):
        raise ValueError('Provide a four-digit year and at least one app')
    bundle = {}
    for i, app in enumerate(data['apps']):
        app.setdefault('id', f'app-{i+1}')
        app.setdefault('accent', '#d8b47c')
        if not app['name'] or not re.fullmatch('#[0-9a-fA-F]{6}',app['accent']) or not app['exhibits']:
            raise ValueError(f'Check name, accent and exhibits in app {i+1}')
        for j,ex in enumerate(app['exhibits']):
            key = f'img/{i}/{j}'
            if ex.get('image'):
                f = (source.parent/ex['image']).resolve()
                if not f.is_relative_to(source.parent) or f.suffix.lower() not in MIME:
                    raise ValueError('Images must be local PNG, JPG or WebP files under the JSON folder')
                bundle[key] = uri(MIME[f.suffix.lower()], f.read_bytes())
            else:
                bundle[key] = placeholder(app,j+1,ex['value'])
            ex.update(image=key,type='shot')
    for name in re.findall(r"src: '(audio/[^']+\.mp3)'", template):
        bundle[name] = uri('audio/mpeg',(ROOT/name).read_bytes())
    scripts = {'data.js':'window.GALLERY_DATA='+safe_json(data)+';', 'audio/sfx.js':(ROOT/'audio/sfx.js').read_text('utf-8')}
    page=template.replace('@@YEAR@@',str(data['year']))
    for name,js in scripts.items():
        page=page.replace(f'<script src="{name}"></script>','<script>'+js+'</script>')
    page=page.replace('<!-- ASSETS -->','<script type="application/json" id="galleryAssets">'+safe_json(bundle)+'</script>')
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(page,encoding='utf-8')
    print(output.name, len(data['apps']), 'apps,', sum(len(a['exhibits']) for a in data['apps']), 'exhibits')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source',nargs='?',type=Path,default=ROOT/'example.json')
    cli.add_argument('-o','--output',type=Path,default=ROOT/'dist/gallery.html')
    args=cli.parse_args()
    build(args.source,args.output)
