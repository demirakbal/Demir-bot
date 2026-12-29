"""Produce a local, replayable demonstration of the bundled retrieval scorer."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import textwrap

STYLE = """
*{box-sizing:border-box}
body{margin:0;color:#142e38;background:#f8f6ef;font:1rem/1.55 system-ui}
main{width:min(68rem,91%);margin:3rem auto}
h1,h2,p{margin:0 0 .8rem}h1{font-size:clamp(2rem,6vw,4.6rem);line-height:1.04;letter-spacing:-.045em}
h2{font-size:2rem;line-height:1.15}a{color:#006158}button{font:inherit;border:1px solid;
border-radius:1.5rem;padding:.3rem 1rem;color:#134e49;background:white;cursor:pointer}
a:focus-visible,button:focus-visible,section:target{outline:3px solid #bd4d21;outline-offset:3px}
small,.tag{font:bold .8rem/1.6 monospace;letter-spacing:.08em;text-transform:uppercase}
nav{display:flex;gap:.45rem;flex-wrap:wrap;margin:2rem 0 1rem}
nav a{flex:1;min-width:9rem;padding:.85rem 1rem;border:1px solid #c1d5ce;
background:#fff;text-decoration:none;border-radius:.65rem}
nav a span{display:block;font:small monospace}
nav a[aria-current]{background:#104441;color:white}
section{padding:1.7rem 0;border-top:1px solid #bacbd5;scroll-margin-top:9rem}
section p{max-width:60ch}aside{background:#12333c;color:white;border-radius:1rem;padding:1.6rem}
aside strong{font-size:3rem;display:block;font-variant-numeric:tabular-nums}
table{width:100%;border-spacing:0;text-align:left}th,td{border-bottom:1px solid #42606a;padding:.7rem 0}
.hit{color:#9ff0c6}.miss{color:#ffbd91}footer{margin-top:2rem}
.layout{display:grid;grid-template-columns:1.15fr 1fr;gap:3rem;align-items:start}
@media(max-width:40rem){.layout{display:flex;flex-direction:column-reverse;gap:1rem}aside{width:100%}}
@media screen and (min-width:40.01rem) and (prefers-reduced-motion:no-preference){
 .story aside{position:sticky;top:24vh}.story section{min-height:65vh;padding-top:12vh}
 .story tr{transition:background .35s ease}.story[data-stage="1"] .miss{background:#564236}
 .story[data-stage="2"] strong{color:#9ff0c6}.story nav{position:sticky;top:0;background:#f8f6ef;padding:.7rem 0;z-index:2}
 .story section.active h2{color:#006158}}
@media(prefers-reduced-motion:reduce),(max-width:40rem){button{display:none}}
@media print{body{font-size:10pt;background:white}main{margin:0;width:100%}button,nav{display:none}
section{break-inside:avoid}aside,.hit,.miss{background:white;color:black}}
"""
SCRIPT = """
const toggle = document.querySelector('button'), main = document.querySelector('main');
const parts = [...document.querySelectorAll('section')], links = [...document.querySelectorAll('nav a')];
const canMove = matchMedia('(min-width:40.01rem) and (prefers-reduced-motion:no-preference)');
function sync(){
 const enabled = main.classList.contains('story');
 let ix = parts.findLastIndex(p => p.getBoundingClientRect().top <= innerHeight * .48);
 if (innerHeight+scrollY >= document.documentElement.scrollHeight-2) ix = parts.length-1;
 ix = Math.max(0,ix);
 main.dataset.stage = enabled ? ix : '';
 parts.forEach((p,i) => {p.classList.toggle('active',enabled && ix===i);
  if(enabled && i===ix) links[i].setAttribute('aria-current','step');
  else links[i].removeAttribute('aria-current');});
}
function mode(enable){
 main.classList.toggle('story',enable);
 toggle.setAttribute('aria-pressed',String(enable));
 toggle.textContent=enable?'Use static view':'Follow the scroll walkthrough';
 if (enable) addEventListener('scroll',sync,{passive:true});
 else removeEventListener('scroll',sync);
 sync();
}
if (Array.prototype.findLastIndex) {
 toggle.hidden=false;
 toggle.onclick=()=>mode(canMove.matches && !main.classList.contains('story'));
 canMove.addEventListener('change',()=>mode(false));
}
"""


def handout(path, stages, phrase):
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.colors import HexColor
    c=Canvas(str(path),pagesize=(595,842))
    c.setTitle('Inside a retrieval miss')
    def line(x,y,value,size=12,font='Helvetica',color='#12333c'):
        c.setFillColor(HexColor(color))
        c.setFont(font,size)
        c.drawString(x,y,value)
    line(44,786,'DEMIR BOT     /     RETRIEVAL LAB                                      01   /   01',10,'Courier-Bold')
    line(44,724,'Inside a retrieval miss',38,'Helvetica-Bold')
    line(44,691,'How can a search find the right page and still miss the answer?',14)
    c.setFillColor(HexColor('#12333c'))
    c.roundRect(44,556,507,102,12,fill=1,stroke=0)
    line(62,621,phrase,16,'Helvetica-Bold','#ffffff')
    line(62,583,'A   p2 / rank 2   HIT          B   p3 / rank 3   MISS',13,'Courier-Bold','#a5efcf')
    for i,(name,filename,text) in enumerate(stages):
        y=505-125*i
        line(44,y,f'0{i+1}',14,'Courier-Bold','#006158')
        line(88,y,name,18,'Helvetica-Bold')
        line(380,y,filename,12,'Courier','#006158')
        for n,s in enumerate(textwrap.wrap(text,70)):
            line(88,y-24-n*17,s)
    line(44,103,'REPLAY THE SYNTHETIC EXAMPLE',10,'Courier-Bold','#006158')
    line(44,81,'python3 score.py cases.json',13,'Courier-Bold')
    line(44,54,'Compare the output with report.json. The labels come from a fixture, not a live model.',11)
    c.showPage()
    c.save()


def record(dest, stages, phrase, report):
    """Render a silent, timed replay of actual scorer output. No camera or desktop access."""
    from PIL import Image, ImageDraw, ImageFont
    font_paths=['/System/Library/Fonts/Helvetica.ttc','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                'C:/Windows/Fonts/arial.ttf']
    face=next((x for x in font_paths if Path(x).is_file()),None)
    if not face:
        raise RuntimeError('Install DejaVu Sans, Helvetica or Arial for video rendering')
    fonts={n:ImageFont.truetype(face,n) for n in (20,24,28,40,58)}
    fps=12
    command=['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-n','-f','rawvideo',
             '-pix_fmt','rgb24','-s','1280x720','-r',str(fps),'-i','pipe:0','-an','-vcodec',
             'libx264','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',str(dest/'walkthrough.mp4')]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as process:
        for i,(name,filename,text) in enumerate(stages):
            image=Image.new('RGB',(1280,720),'#f8f6ef')
            draw=ImageDraw.Draw(image)
            def line(x,y,s,size=24,color='#12333c'):
                draw.text((x,y),s,font=fonts[size],fill=color)
            line(65,46,'DEMIR BOT     /     RETRIEVAL LAB                                       SYNTHETIC DATA    /    REPLAY',20)
            line(65,123,f'0{i+1}     {name}',58)
            line(66,219,filename,28,'#006158')
            for n,s in enumerate(textwrap.wrap(text,35)):
                line(66,291+n*39,s,28)
            draw.rounded_rectangle((640,125,1210,595),22,'#12333c')
            line(686,171,['Expected pages','Top two results','Hit rate'][i],40,'white')
            for j,key in enumerate(('A','B')):
                rank=report['cases'][key]['rank']
                detail=[['Expected p2','Expected p3'][j],['p1, p2','p1, p2   /   p3 beyond cutoff'][j],
                        'Hit at rank '+str(rank) if rank else 'Miss'][i]
                line(686,277+78*j,key+'     '+detail,28,'#a5efcf' if not j else '#ffbd91')
            line(686,494,['C has no expected page','C returns no pages',phrase.split(': ')[1]][i],24,'white')
            line(65,630,'Replay locally with python3 score.py cases.json',24)
            for f in range(15*fps):
                x=int((i*15*fps+f+1)*1280/(45*fps))
                draw.rectangle((0,708,x,719),fill='#08716a')
                process.stdin.write(image.tobytes())
        process.stdin.close()
        if process.wait():
            raise RuntimeError('Video encoding failed')


def build(dest, pdf=False, video=False):
    root=Path(__file__).resolve().parents[2]/'ai-rag-evaluation'
    spec=importlib.util.spec_from_file_location('scorer',root/'tools/score.py')
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    data=root/'examples/cases.json'
    run=json.loads(data.read_text())
    report=module.summary(run)
    a,b=report['cases']['A'],report['cases']['B']
    if (run['k']!=2 or a['rank']!=2 or b['rank']!=0 or
            [(c['id'],c['expected'],c['retrieved']) for c in run['cases']] !=
            [('A','p2',['p1','p2']),('B','p3',['p1','p2','p3']),('C',None,[])]
            or report['abstention']['value']!=1):
        raise ValueError('example changed, update the walkthrough before publishing')
    phrase=f"Top-{run['k']} hit rate: {report['hit']['value']:.0%} across {report['hit']['n']} answerable questions."
    stages=[('Input','cases.json','Three synthetic queries have recorded rankings. A expects page p2. B expects p3. C is unanswerable and is scored separately.'),
            ('Ranking','score.py','The scorer takes the first two pages. A finds p2 at rank 2. B ranks p3 third. The page was parsed but falls outside the cutoff.'),
            ('Result','report.json',phrase+' C correctly abstains. The labels were supplied in advance. No live model was involved.')]
    dest.mkdir()
    shutil.copyfile(data,dest/'cases.json')
    shutil.copyfile(root/'tools/score.py',dest/'score.py')
    (dest/'report.json').write_text(json.dumps(report,indent=2))
    (dest/'README.md').write_text('# Inside a retrieval miss\n\n'+phrase+
        ' Run \x60python3 score.py cases.json\x60 and compare with [report.json](report.json). '
        'These are synthetic traces. [Open the map](index.html).\n')
    nav,sections,script=[],[],[]
    for i,(name,path,text) in enumerate(stages):
        nav.append(f'<a href="#step{i}">0{i+1} · {name}<span>{path}</span></a>')
        sections.append(f'<section id="step{i}"><h2>{name}</h2><p>{text}</p><a href="{path}">{path}</a></section>')
        script.append(f'{15*i}–{15*(i+1)} s | {name}\n{text}')
    (dest/'walkthrough.txt').write_text('\n\n'.join(script))
    page='''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Inside a retrieval miss</title><style>'''+STYLE+'''</style>
<main><p class="tag">Demir Bot &nbsp; / &nbsp; Retrieval lab</p>
<h1>Inside a retrieval miss</h1>
<p>How can search find the right page and still miss the answer?</p>
<button type="button" aria-pressed="false" hidden>Follow the scroll walkthrough</button>
<nav aria-label="Local data flow">'''+''.join(nav)+'''</nav>
<p><small>Solid steps show local processing</small> · Synthetic input, Python scorer and saved report. No external service.</p>
<div class="layout"><div>'''+''.join(sections)+'''</div>
<aside><small>Hit rate at two results</small><strong>50%</strong>
<table><tr><th>Query</th><th>Page</th><th>Rank</th></tr>
<tr class="hit"><td>A</td><td>p2</td><td>2 · Hit</td></tr>
<tr class="miss"><td>B</td><td>p3</td><td>3 · Miss</td></tr></table>
<p>C has no expected answer.</p></aside></div>
<footer><a href="walkthrough.txt">45-second script</a> · Print for a handout</footer></main>
<script>'''+SCRIPT+'</script></html>'
    if pdf:
        handout(dest/'handout.pdf',stages,phrase)
    if video:
        record(dest,stages,phrase,report)
    for enabled,path,name in [(pdf,'handout.pdf','One-page handout'),(video,'walkthrough.mp4','Silent replay')]:
        if enabled:
            page=page.replace('</footer>',f' · <a href="{path}">{name}</a></footer>')
    (dest/'index.html').write_text(page, encoding='utf-8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--pdf',action='store_true',help='Requires ReportLab')
    parser.add_argument('--video',action='store_true',help='Requires Pillow and ffmpeg with libx264')
    args=parser.parse_args()
    build(args.output,args.pdf,args.video)
