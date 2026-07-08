# -*- coding: utf-8 -*-
"""
Etiquetado automatico con LLaVA via Ollama local.
Crea un .txt por imagen en la carpeta train, con la palabra de activacion + descripcion.
Requisitos:
  - Ollama corriendo  |  ollama pull llava  |  pip install requests
Uso:  python etiquetar_ollama.py
"""
import os, sys, base64, requests

CARPETA = r"C:\Users\asdhe\Documents\MEGA\Tesis\Versiaones\train"
if len(sys.argv) > 1:
    CARPETA = sys.argv[1]

TRIGGER = "ayahuma"          # palabra de activacion
MODELO  = "llava"
API     = "http://localhost:11434/api/generate"
PROMPT  = ("Describe this image in one concise English paragraph for an image-generation "
           "training caption. Focus on the traditional Andean 'Aya Uma / Diablo Huma' costume: "
           "the mask, horns, colors, fabrics, patterns and accessories, plus pose and background. "
           "Do not add commentary, only the description.")
EXT = {".png", ".jpg", ".jpeg", ".webp"}

imgs = sorted(f for f in os.listdir(CARPETA) if os.path.splitext(f)[1].lower() in EXT)
if not imgs:
    print(f"No hay imagenes en:\n  {CARPETA}\nEjecuta antes preparar_dataset.py.")
    raise SystemExit

for f in imgs:
    ruta = os.path.join(CARPETA, f)
    with open(ruta, "rb") as fh:
        b64 = base64.b64encode(fh.read()).decode()
    try:
        r = requests.post(API, json={"model": MODELO, "prompt": PROMPT,
                                     "images": [b64], "stream": False}, timeout=180)
        r.raise_for_status()
        desc = r.json().get("response", "").strip().replace("\n", " ")
    except Exception as e:
        print(f"  [ERROR] {f}: {e}  (¿Ollama corriendo? ¿hiciste 'ollama pull llava'?)")
        continue
    caption = f"{TRIGGER}, {desc}"
    with open(os.path.splitext(ruta)[0] + ".txt", "w", encoding="utf-8") as fh:
        fh.write(caption)
    print(f"  {f} -> {os.path.splitext(f)[0]}.txt")
print("\nListo. Revisa manualmente los .txt antes de entrenar.")
