# Genera favicon.ico, apple-touch-icon.png e iconos 192/512 desde la libélula del logotipo.
# Uso: python3 -I scripts/favicon/hacer.py docs/wp-content/uploads/2021/03/cropped-imageonline-co-transparentimage-4-300x300.png docs
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
px = [(r, g, b, 0) if r > 235 and g > 235 and b > 235 else (r, g, b, a) for r, g, b, a in im.getdata()]
im.putdata(px)
print("modo", Image.open(src).mode, "alfa min", im.getchannel("A").getextrema())
# icono a toda escala para el .ico (sin margen, se ve mejor en 16 px)
bbox = im.getbbox() or (0, 0, *im.size)
recorte = im.crop(bbox)
def cuadrado(img, lado, margen, fondo):
    lienzo = Image.new("RGBA", (lado, lado), fondo)
    util = int(lado * (1 - 2 * margen))
    c = img.copy(); c.thumbnail((util, util), Image.LANCZOS) if max(c.size) >= util else None
    if max(c.size) < util:
        f = util / max(c.size); c = c.resize((round(c.width * f), round(c.height * f)), Image.LANCZOS)
    lienzo.alpha_composite(c, ((lado - c.width) // 2, (lado - c.height) // 2))
    return lienzo
transp = (0, 0, 0, 0); cal = (0xFB, 0xF8, 0xF1, 255)
cuadrado(recorte, 48, 0.02, cal).save(f"{out}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
cuadrado(recorte, 180, 0.12, cal).convert("RGB").save(f"{out}/apple-touch-icon.png", optimize=True)
cuadrado(recorte, 192, 0.12, cal).save(f"{out}/icono-192.png", optimize=True)
cuadrado(recorte, 512, 0.12, cal).save(f"{out}/icono-512.png", optimize=True)
