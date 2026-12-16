# Derivadas ligeras (WebP) de las fotos que usa el diseño nuevo.
# uso: python3 -I fotos.py DOCS SALIDA [PREFIJO]
#      con PREFIJO solo rehace las fotos cuyo nombre empieza así (p. ej. satelite-), sin tocar las demás
import sys,os
from PIL import Image,ImageOps
D,OUT=sys.argv[1],sys.argv[2]
U='wp-content/uploads/'
# nombre: (origen, ancho, alto, foco_x, foco_y[, parte])   foco = punto que debe quedar centrado (0..1)
F={
 'portada-terapias':  (U+'2025/06/IMG_3822filter.jpg',860,1075,.40,.5),
 'portada-coworking': (U+'2025/05/landing02.jpg',860,1075,.33,.5),
 'practica-psicologia':(U+'2023/12/Home_Psicologia-485x367-1.png',580,725,.42,.5),
 'practica-nutricion': (U+'2023/12/Nut1r.jpg',580,725,.5,.5),
 'practica-somatica':  (U+'2023/12/DescargaPsicoCorporal_600.jpg',580,725,.5,.5),
 'practica-mindfulness':(U+'2024/04/Mindfulness_Thumb.jpg',580,725,.6,.5),
 'practica-yoga':      (U+'2023/12/yoga_66444438_430805184186950_5591972229270689879_n.jpg',580,725,.3,.5),
 'practica-sonoterapia':(U+'2023/12/pexels-mauro-savoca-7531292-scaled.jpg',580,725,.5,.45),
 'practica-meditacion':(U+'2023/12/Home_Meditacion-485x367-1.png',580,725,.32,.5),
 'practica-masaje':    (U+'2023/11/Group-18.png',580,725,.5,.5),
 'retrato-manuel-lameiro':(U+'2024/02/Perfiles-03_500px.png',320,320,.5,.5),
 'retrato-lucia-martinez':(U+'2024/02/Perfiles-02_500px.png',320,320,.5,.5),
 'retrato-barbara-carbajal':(U+'2026/02/Barbara-Carbajal-4.jpg',320,320,.5,.5),
 'retrato-ana-andrade':(U+'2026/06/Ana-Andrade-perfil.png',320,320,.5,.5),
 'retrato-roberto-linares':(U+'2024/11/Perfiles-08_500px.jpg',320,320,.5,.5),
 'retrato-hayat-lanouar':(U+'2024/02/Perfiles-05_500px.png',320,320,.5,.5),
 'retrato-maria-nunez':(U+'2024/02/Perfiles-01_500px.png',320,320,.5,.5),
 'retrato-rocio-quinteiro':('perfiles/img/rocio-quinteiro-cara.webp',320,320,.5,.5),
 'retrato-elisabet-ros':('perfiles/img/elisabet-ros-cara.webp',320,320,.5,.5),
 'retrato-mari-alves':('perfiles/img/mari-alves-cara.webp',320,320,.5,.5),
 'lampara-de-sal':     (U+'2025/06/SalaUmbral-03-1.jpg',600,750,.62,.5),
 'sala-esencia':       (U+'2025/06/SalaEsencia-04-1.jpg',1000,750,.5,.5),
 'sala-esencia-2':     (U+'2025/06/SalaEsencia-05-1.jpg',1000,750,.5,.5),
 'sala-umbral':        (U+'2025/06/SalaUmbral-01-1.jpg',1000,750,.5,.5),
 'sala-umbral-2':      (U+'2025/06/SalaUmbral-02-1.jpg',1000,750,.5,.5),
 'sala-amanecer':      (U+'2025/06/SalaAmanecer-04-1.jpg',1000,750,.5,.5),
 'sala-nido':          (U+'2025/06/SalaNido-03-1.jpg',1000,750,.5,.5),
 'sala-nido-2':        (U+'2025/06/SalaNido-02-1.jpg',1000,750,.5,.5),
 'sala-eter':          (U+'2025/06/SalaEter-02-1.jpg',1000,750,.5,.5),
 'pasillo':            (U+'2025/06/Otros-01-1.jpg',1000,750,.5,.5),
 'pasillo-arco':       (U+'2025/06/Otros-01-1.jpg',600,750,.52,.5),
}

# --- Salas: las cinco puertas de la portada y todas las fotos de cada sala (en el orden de la web anterior)
F.update({
 'puerta-esencia':  (U+'2025/06/SalaEsencia-04-1.jpg',480,640,.42,.5),
 'puerta-umbral':   (U+'2025/06/SalaUmbral-01-1.jpg',480,640,.55,.5),
 'puerta-amanecer': (U+'2025/06/SalaAmanecer-04-1.jpg',480,640,.38,.5),
 'puerta-nido':     (U+'2025/06/SalaNido-03-1.jpg',480,640,.45,.5),
 'puerta-eter':     (U+'2025/06/SalaEter-02-1.jpg',480,640,.62,.5),
 'libelula-arco':   (U+'2025/01/Teots_Slide04-Libelula.jpg',600,750,.86,.5),
})
SALAS={'esencia':['SalaEsencia-01-1','SalaEsencia-02-1','SalaEsencia-03-1','SalaEsencia-04-1','SalaEsencia-05-1','SalaAmanecer-06-2'],
       'umbral':['SalaUmbral-01-1','SalaUmbral-02-1','SalaUmbral-03-1'],
       'amanecer':['SalaAmanecer-01-1','SalaAmanecer-02-1','SalaAmanecer-03-1','SalaAmanecer-04-1','SalaAmanecer-05-1','SalaAmanecer-06-1'],
       'nido':['SalaNido-01-1','SalaNido-02-1','SalaNido-03-1','SalaNido-04-1'],
       'eter':['SalaEter-02-1','SalaEter-01-1']}
for sala,fotos in SALAS.items():
    for i,f in enumerate(fotos,1): F[f'{sala}-{i}']=(U+'2025/06/'+f+'.jpg',1000,750,.5,.5)
# --- Perfil de Manuel Lameiro
F.update({
 'manuel-lameiro-retrato':   (U+'elementor/thumbs/Mannu-Perfil_01-r5dc19ik39ysxbueh16rcioysz4muydaenwq1ozs7s.png',860,1075,.5,.5),
 'manuel-lameiro-meditando': (U+'2023/04/Mannu-Perfil_02.png',532,665,.5,.55),
 'manuel-lameiro-fondo':     (U+'2024/02/andreas-haslinger-sJSu5qKXUKk-unsplash.jpg',1600,900,.5,.5),
 'manuel-lameiro-psicologia':(U+'elementor/thumbs/cristian-escobar-abkEAOjnY0s-unsplash-r5dc1agaytk6z4gaq16ndarlbxtpcz8ofai0w6kgbk.jpg',600,400,.5,.5),
 'manuel-lameiro-descarga':  (U+'2023/04/Home_Descarga-485x365-1.png',485,365,.5,.5),
 'manuel-lameiro-eneagrama': (U+'2023/09/Eneagrama_LogoTeots-01.png',600,600,.5,.5),
})
# --- Perfil de Mari Alves (diciembre de 2026): su retrato y el lago al atardecer que ya tenía de fondo
F.update({
 'mari-alves-retrato': ('perfiles/img/mari-alves.webp',860,1075,.5,.5),
 'mari-alves-fondo':   (U+'2024/02/dino-reichmuth-YIaRp5Pn4bM-unsplash.jpg',1600,900,.5,.5),
})
# --- Tarifas (diciembre de 2026): la Sala Nido en el arco de la portada
F.update({
 'portada-tarifas': (U+'2025/06/SalaNido-01-1.jpg',860,1075,.62,.5),
})
# --- A Coruña (diciembre de 2026): la sala de la calle Pozo, para su página y para el mosaico de Inicio
F.update({
 'portada-coruna': (U+'2025/06/Unidad31.jpg',860,1075,.56,.5),
 'coruna-1': (U+'2025/06/Unidad2.jpg',1000,750,.5,.5),
 'coruna-2': (U+'2025/06/Unidad31.jpg',1000,750,.5,.5),
 'coruna-3': (U+'2025/06/Unidad51.png',1000,750,.5,.5),
 'coruna-4': (U+'2025/06/Unidad41ok.png',1000,750,.5,.5),
 'coruna-arco': (U+'2025/06/Unidad51.png',600,750,.34,.5),
})
# --- Los otros ocho perfiles (diciembre de 2026), con el prefijo de su slug:
#     retrato para el arco, fondo de la frase (el que tenían de fondo en la versión anterior) y alguna foto más
F.update({
 'lucia-martinez-retrato':       (U+'2023/10/PerfilLucia_500.jpg',860,1075,.5,.5),
 'lucia-martinez-fondo':         (U+'2024/02/edurne-tx-anVS-UkAsPU-unsplash.jpg',1600,900,.5,.5),
 'lucia-martinez-logo':          (U+'2024/02/Transparent-Logo.png',900,547,.5,.5),
 'yoga-barbara-carbajal-retrato':(U+'2026/02/Barbara-Carbajal-4.jpg',860,1075,.5,.5),
 'yoga-barbara-carbajal-fondo':  (U+'2023/11/9vRvPux7HwNRqwuV7FfeJYeNQw.webp',1600,900,.5,.5),
 'yoga-barbara-carbajal-yoga':   (U+'2026/02/Barbara-Carbajal-3-1.jpeg',900,600,.5,.5),
 'ana-andrade-retrato':          (U+'2026/07/Ana-Andrade-Perfil.jpg',860,1075,.5,.4),
 'ana-andrade-fondo':            (U+'2026/06/Picture1.png',1600,900,.5,.5),
 'roberto-linares-retrato':      (U+'2024/11/Rober-2.jpg',860,1075,.5,.45),
 'roberto-linares-fondo':        (U+'2024/02/cristian-escobar-abkEAOjnY0s-unsplash.jpg',1600,900,.5,.5),
 'roberto-linares-cerca':        (U+'2024/11/rober-1-scaled.jpg',600,750,.5,.4),
 'hayat-lanouar-retrato':        (U+'2023/12/hayat-nature.jpg',860,1075,.78,.5),
 'hayat-lanouar-fondo':          (U+'2024/02/elena-zakharova-LH6GKnoVOsw-unsplash.jpg',1600,900,.5,.5),
 'maria-sonoterapia-retrato':    (U+'2023/02/IMG_20230222_124706-min.jpg',860,1075,.5,.5),
 'maria-sonoterapia-fondo':      (U+'2024/02/uta-scholl-z-XneEp44T8-unsplash.jpg',1600,900,.5,.5),
 'rocio-quinteiro-retrato':      ('perfiles/img/rocio-quinteiro.webp',860,1075,.58,.5),
 'rocio-quinteiro-fondo':        (U+'2024/02/edurne-tx-anVS-UkAsPU-unsplash.jpg',1600,900,.5,.5),
 'elisabet-ros-retrato':         ('perfiles/img/elisabet-ros.webp',860,1075,.5,.35),
 'elisabet-ros-fondo':           ('perfiles/img/elisabet-mariposas.webp',1600,900,.5,.5),
})
# --- Tarifas de Manuel (diciembre de 2026): el fondo de su frase
F.update({
 'tarifas-2026-manuel-fondo': (U+'2021/10/pexels-pixabay-48794-1024x687.jpg',1600,900,.5,.5),
})
# --- Megamenú (diciembre de 2026): las puertas de las salas, en pequeño
F.update({
 'menu-esencia':  (U+'2025/06/SalaEsencia-04-1.jpg',240,320,.42,.5),
 'menu-umbral':   (U+'2025/06/SalaUmbral-01-1.jpg',240,320,.55,.5),
 'menu-amanecer': (U+'2025/06/SalaAmanecer-04-1.jpg',240,320,.38,.5),
 'menu-nido':     (U+'2025/06/SalaNido-03-1.jpg',240,320,.45,.5),
 'menu-eter':     (U+'2025/06/SalaEter-02-1.jpg',240,320,.62,.5),
 'menu-coruna':   (U+'2025/06/Unidad31.jpg',240,320,.56,.5),
})
# --- Actividades (diciembre de 2026): el círculo de cojines de la Sala Nido en la portada y una foto por propuesta.
#     La meditación y la descarga psico-corporal usan las que ya había: practica-meditacion y practica-somatica.
F.update({
 'actividades-portada': (U+'2025/06/SalaNido-02-1.jpg',860,1075,.505,.6,.87),   # acercada: deja fuera la rejilla del techo
 'actividades-yoga':    (U+'2026/02/Barbara-Carbajal-3-1.jpeg',580,725,.5,.5),
 'actividades-charlas': ('perfiles/img/elisabet-mariposas.webp',580,725,.4,.5),
 'actividades-retiro':  ('perfiles/img/elisabet-mariposas.webp',580,725,.82,.5),
 'actividades-pareja':  (U+'2026/06/Picture1.png',580,725,.25,.5),
})
# --- Órbitas de las portadas (16-12-2026): las fotos pequeñas que acompañan al arco, como en la Enciclopedia de APDER.
#     Cuadradas, porque se ven en círculo. La foto grande de cada portada es la que ya había.
F.update({
 'satelite-yoga':          (U+'2023/12/yoga_66444438_430805184186950_5591972229270689879_n.jpg',320,320,.3,.5),
 'satelite-masaje':        (U+'2023/11/Group-18.png',320,320,.5,.45),
 'satelite-nido':          (U+'2025/06/SalaNido-03-1.jpg',320,320,.45,.6),
 'satelite-umbral':        (U+'2025/06/SalaUmbral-02-1.jpg',320,320,.68,.55),
 'satelite-amanecer':      (U+'2025/06/SalaAmanecer-02-1.jpg',320,320,.5,.5),
 'satelite-coruna':        (U+'2025/06/Unidad2.jpg',320,320,.3,.5),
 'satelite-coruna-ventana':(U+'2025/06/Unidad41ok.png',320,320,.72,.5),
 'satelite-barbara-yoga':  (U+'2026/02/Barbara-Carbajal-3-1.jpeg',320,320,.5,.42),
})
SOLO=sys.argv[3] if len(sys.argv)>3 else ''
tot=0
for name,v in F.items():
    if SOLO and not name.startswith(SOLO): continue
    src,w,h,fx,fy=v[:5]; z=v[5] if len(v)>5 else 1   # sexto valor, opcional: parte de la foto que se aprovecha (menos de 1 acerca)
    im=Image.open(os.path.join(D,src)); im=ImageOps.exif_transpose(im).convert('RGBA')
    fondo=Image.new('RGBA',im.size,(255,255,255,255)); fondo.alpha_composite(im); im=fondo.convert('RGB')   # lo transparente, sobre blanco
    W,H=im.size; r=w/h
    if W/H>r: cw,ch=int(round(H*r)),H
    else: cw,ch=W,int(round(W/r))
    if z<1: cw,ch=int(round(cw*z)),int(round(ch*z))
    x=min(max(0,int(round(fx*W-cw/2))),W-cw); y=min(max(0,int(round(fy*H-ch/2))),H-ch)
    im=im.crop((x,y,x+cw,y+ch))
    if cw>w: im=im.resize((w,h),Image.LANCZOS)
    p=os.path.join(OUT,name+'.webp'); im.save(p,'WEBP',quality=82,method=6); tot+=os.path.getsize(p)
    print(f'{name:28s} {im.size[0]}x{im.size[1]} {os.path.getsize(p)//1024:4d} KB')
print('total',tot//1024,'KB')
