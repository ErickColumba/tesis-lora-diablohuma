# -*- coding: utf-8 -*-
"""
Prepara el dataset para entrenar el LoRA.
Recorta a cuadrado (centro) y redimensiona a 1024x1024.
Requisito:  pip install pillow
Uso:        python preparar_dataset.py
(opcional)  python preparar_dataset.py "C:\\otra\\carpeta\\originales"
"""
import os, sys
from PIL import Image, ImageOps

SRC = r"C:\Users\asdhe\Documents\MEGA\Tesis\Versiaones\originales"
DST = r"C:\Users\asdhe\Documents\MEGA\Tesis\Versiaones\train"
if len(sys.argv) > 1:
    SRC = sys.argv[1]
    DST = os.path.join(os.path.dirname(SRC.rstrip("\\/")), "train")

SIZE = 1024
PREFIJO = "diablohuma"
EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}

os.makedirs(DST, exist_ok=True)
archivos = sorted(f for f in os.listdir(SRC) if os.path.splitext(f)[1].lower() in EXT)
if not archivos:
    print(f"No hay imagenes en:\n  {SRC}\nCopia ahi tus fotos y vuelve a ejecutar.")
    raise SystemExit

n = 0
for f in archivos:
    try:
        im = Image.open(os.path.join(SRC, f))
        im = ImageOps.exif_transpose(im).convert("RGB")
        im = ImageOps.fit(im, (SIZE, SIZE), Image.LANCZOS, centering=(0.5, 0.5))
        n += 1
        out = f"{PREFIJO}_{n:03d}.png"
        im.save(os.path.join(DST, out), "PNG")
        print(f"  {f}  ->  {out}")
    except Exception as e:
        print(f"  [SALTADA] {f}: {e}")
print(f"\nListo: {n} imagenes en:\n  {DST}\n(a {SIZE}x{SIZE})")
print("Siguiente paso: python etiquetar_ollama.py")
