import math,os,hashlib
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img','plots')+'/'
def save(svg):
    svg=svg.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" style="background:#10131b" font-family="system-ui,sans-serif" ',1)
    os.makedirs(OUT,exist_ok=True);n=hashlib.md5(svg.encode()).hexdigest()[:10]+'.svg'
    open(OUT+n,'w').write(svg);return f'<img class="plot" src="img/plots/{n}" alt="graphique">'
def plot(fns,x0,x1,y0,y1,w=520,h=200,xt=None,yt=None,xl='t (ms)',labels=None,dash=None):
    """fns: list of (fonction, couleur). Renvoie un SVG simple, lisible en sombre."""
    P=34
    X=lambda x:P+(x-x0)/(x1-x0)*(w-2*P)
    Y=lambda y:h-P+ (-(y-y0)/(y1-y0))*(h-2*P)
    s=[f'<svg viewBox="0 0 {w} {h}" class="plot" role="img">']
    for v in (xt or []):
        s.append(f'<line x1="{X(v):.1f}" y1="{P/2}" x2="{X(v):.1f}" y2="{h-P}" stroke="#2a303c"/><text x="{X(v):.1f}" y="{h-P+14}" fill="#8b93a3" font-size="10" text-anchor="middle">{str(v).replace(".",",")}</text>')
    for v in (yt or []):
        s.append(f'<line x1="{P}" y1="{Y(v):.1f}" x2="{w-P/2}" y2="{Y(v):.1f}" stroke="#2a303c"/><text x="{P-5}" y="{Y(v)+3:.1f}" fill="#8b93a3" font-size="10" text-anchor="end">{str(v).replace(".",",")}</text>')
    s.append(f'<line x1="{P}" y1="{Y(0):.1f}" x2="{w-P/2}" y2="{Y(0):.1f}" stroke="#8b93a3"/><line x1="{P}" y1="{P/2}" x2="{P}" y2="{h-P}" stroke="#8b93a3"/>')
    s.append(f'<text x="{w-P/2}" y="{Y(0)-5:.1f}" fill="#8b93a3" font-size="10" text-anchor="end">{xl}</text>')
    for i,(f,c) in enumerate(fns):
        pts=[]
        for k in range(601):
            x=x0+(x1-x0)*k/600;pts.append(f'{X(x):.1f},{Y(f(x)):.1f}')
        d=' stroke-dasharray="6 4"' if dash and dash[i] else ''
        s.append(f'<polyline fill="none" stroke="{c}" stroke-width="2"{d} points="{" ".join(pts)}"/>')
    s.append('</svg>')
    svg=''.join(s);leg=''
    if labels: leg='<p class="leg">'+' &nbsp; '.join(f'<span class="k{ {"#5c8cff":1,"#6fd38a":2,"#ff9a5c":3}.get(c,1)}">━</span> {l}' for (_,c),l in zip(fns,labels))+'</p>'
    return save(svg)+leg
def spectre(barres,fmax,amax,w=520,h=170):
    P=34;X=lambda f:P+f/fmax*(w-2*P);Y=lambda a:h-P-a/amax*(h-2*P)
    s=[f'<svg viewBox="0 0 {w} {h}" class="plot" role="img"><line x1="{P}" y1="{h-P}" x2="{w-P/2}" y2="{h-P}" stroke="#8b93a3"/><line x1="{P}" y1="{P/2}" x2="{P}" y2="{h-P}" stroke="#8b93a3"/>',
       f'<text x="{w-P/2}" y="{h-P+14}" fill="#8b93a3" font-size="10" text-anchor="end">f (Hz)</text><text x="{P+4}" y="{P/2+8}" fill="#8b93a3" font-size="10">amplitude (V)</text>']
    for f,a,lab in barres:
        s.append(f'<line x1="{X(f):.1f}" y1="{h-P}" x2="{X(f):.1f}" y2="{Y(a):.1f}" stroke="#5c8cff" stroke-width="4"/><text x="{X(f):.1f}" y="{Y(a)-6:.1f}" fill="#e5e5e5" font-size="11" text-anchor="middle">{lab}</text><text x="{X(f):.1f}" y="{h-P+14}" fill="#8b93a3" font-size="10" text-anchor="middle">{f}</text>')
    s.append('</svg>');return save(''.join(s))
def rect(t,T,a):
    return a if (t%T)<T/2 else -a
