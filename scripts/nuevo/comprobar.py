# Comprueba una página nueva contra la original: textos visibles, enlaces, imágenes, ids.
# uso: python3 -I comprobar.py DOCS pagina(terapias|coworking) original.html vis-desktop.txt vis-movil.txt
import sys,os,re,html,unicodedata
from html.parser import HTMLParser
DOCS,PG,ORIG,VD,VM=sys.argv[1:6]
nuevo=open(os.path.join(DOCS,PG,'index.html'),encoding='utf-8').read()
orig=open(ORIG,encoding='utf-8').read()
def norm(s):
    s=html.unescape(s); s=unicodedata.normalize('NFKD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r'[^\w€%+]+',' ',s.lower()); return re.sub(r'\s+',' ',s).strip()
class T(HTMLParser):
    def __init__(s): super().__init__(); s.t=[]; s.skip=0; s.hrefs=[]; s.imgs=[]; s.ids=[]
    def handle_starttag(s,tag,a):
        a=dict(a)
        if tag in('script','style','svg'): s.skip+=1
        if 'id' in a: s.ids.append(a['id'])
        if tag=='a' and a.get('href') is not None: s.hrefs.append(a['href'])
        if tag=='img': s.imgs.append(a); s.t.append(a.get('alt') or '')
        for k in ('aria-label',): 
            if a.get(k): s.t.append(a[k])
    def handle_endtag(s,tag):
        if tag in('script','style','svg'): s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.t.append(d)
p=T(); p.feed(nuevo); texto=norm(' '.join(p.t))
# 1) textos visibles del original
falt=[]
for f in (VD,VM):
    for l in open(f,encoding='utf-8').read().split('\n'):
        n=norm(l)
        if len(n)<2: continue
        # trozos separados por • en la versión móvil
        for trozo in [x for x in re.split(r'•',l) if norm(x)]:
            if norm(trozo) not in texto and l not in falt: falt.append(l)
print(f'[{PG}] líneas visibles del original que no están tal cual en la nueva: {len(falt)}')
for l in falt: print('   ·',l[:150])
# 2) enlaces
oh=set(html.unescape(x) for x in re.findall(r'href="([^"]*)"',orig))
ext=[h for h in p.hrefs if re.match(r'(https?:|mailto:|tel:)',h)]
nuevos=[h for h in dict.fromkeys(ext) if h not in oh]
print(f'[{PG}] enlaces externos: {len(set(ext))}; que NO estaban en la original: {nuevos}')
malos=[]
for h in dict.fromkeys(x for x in p.hrefs if not re.match(r'(https?:|mailto:|tel:)',x)):
    ruta,_,ancla=h.partition('#')
    dest=os.path.normpath(os.path.join(DOCS,PG,ruta)) if ruta else os.path.join(DOCS,PG)
    fich=os.path.join(dest,'index.html') if os.path.isdir(dest) else dest
    if not os.path.isfile(fich): malos.append((h,'no existe')); continue
    if ancla:
        dh=nuevo if not ruta else open(fich,encoding='utf-8',errors='ignore').read()
        if not re.search(r'id=["\']%s["\']'%re.escape(ancla),dh): malos.append((h,'ancla ausente'))
print(f'[{PG}] enlaces internos rotos: {malos}')
# 3) imágenes
mi=[a.get('src') for a in p.imgs if not os.path.isfile(os.path.normpath(os.path.join(DOCS,PG,a.get('src',''))))]
sd=[a.get('src') for a in p.imgs if not (a.get('width') and a.get('height'))]
sa=[a.get('src') for a in p.imgs if a.get('alt') is None]
print(f'[{PG}] imágenes: {len(p.imgs)}; inexistentes: {mi}; sin medidas: {sd}; sin alt: {sa}')
# 4) ids repetidos y anclas internas
dup=sorted(set(i for i in p.ids if p.ids.count(i)>1)); print(f'[{PG}] ids repetidos: {dup}; ids: {sorted(set(p.ids))}')
for extra in re.findall(r'(?:src|href)="(\.\./(?:diseno|perfiles)/[^"]+)"',nuevo):
    if not os.path.isfile(os.path.normpath(os.path.join(DOCS,PG,extra))): print('   FALTA recurso',extra)
