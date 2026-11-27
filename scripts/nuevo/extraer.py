# Extrae el contenido legible de una página Elementor en orden: encabezados, párrafos, enlaces e imágenes.
import re,sys,html
from html.parser import HTMLParser
p=sys.argv[1]
h=open(p,encoding='utf-8').read()
b=h[h.find('<body'):]
b=re.sub(r'<script.*?</script>|<style.*?</style>|<noscript.*?</noscript>|<svg.*?</svg>','',b,flags=re.S)
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.buf=''; s.stack=[]
    def flush(s):
        t=re.sub(r'\s+',' ',s.buf).strip()
        if t: s.out.append('T '+t)
        s.buf=''
    def handle_starttag(s,tag,attrs):
        a=dict(attrs)
        if tag in('h1','h2','h3','h4','h5','h6'): s.flush(); s.buf='['+tag.upper()+'] '
        elif tag=='a':
            s.flush(); s.buf='<A '+(a.get('href') or '')+'> '
        elif tag=='img':
            s.flush(); s.out.append('IMG '+(a.get('data-lazy-src') or a.get('src') or '')+' | alt='+(a.get('alt') or ''))
        elif tag in('p','li','div','section','td','tr','th','br','figure','span') and tag!='span':
            s.flush()
            idv=a.get('id'); cls=a.get('class') or ''
            if idv and not re.match(r'elementor|wpr|menu-|e-n',idv): s.out.append('#ID '+idv)
            m=re.search(r'background-image:\s*url\(([^)]+)\)',a.get('style') or '')
            if m: s.out.append('BG '+m.group(1))
            if 'elementor-hidden' in cls:
                s.out.append('HIDDEN '+' '.join(c for c in cls.split() if c.startswith('elementor-hidden')))
        if tag in('section',) or ('data-ciudad' in a):
            s.out.append('ATTR '+' '.join(f'{k}={v}' for k,v in attrs if k.startswith('data-ciudad') or k=='data-perfil'))
    def handle_endtag(s,tag):
        if tag in('h1','h2','h3','h4','h5','h6','p','li','a','td','th','div'): s.flush()
    def handle_data(s,d): s.buf+=d
x=P(); x.feed(b); x.flush()
prev=None
for l in x.out:
    if l.strip() in('ATTR','T'): continue
    if l==prev: continue
    print(html.unescape(l)); prev=l
