# Preservación digital del Diablo Huma (Aya Uma) con modelos LoRA

Código y procedimiento para construir el conjunto de datos y entrenar un adaptador
**LoRA** sobre **FLUX.2 [klein] 9B** que genera imágenes del traje emblemático del
**Diablo Huma / Aya Uma**, como parte del Trabajo de Titulación en Ingeniería en
Computación Gráfica — Universidad Central del Ecuador.

**Autor:** Erick David Columba Párraga

## Contenido
| Archivo | Descripción |
|---|---|
| `preparar_dataset.py` | Recorta y redimensiona las imágenes a 1024×1024. |
| `etiquetar_ollama.py` | Etiqueta cada imagen con LLaVA (Ollama) y añade la *trigger word*. |
| `FUENTES_IMAGENES.md` | Fuentes de las imágenes y sus licencias (Creative Commons). |
| `LEEME.md` | Guía paso a paso para construir el dataset. |

## Requisitos
```
pip install -r requirements.txt
ollama pull llava
```

## Uso
```
python preparar_dataset.py        # originales/ -> train/ (1024x1024)
python etiquetar_ollama.py        # genera un .txt por imagen (trigger word: ayahuma)
```
Luego se apunta AI Toolkit a la carpeta `train/` para entrenar el LoRA.

> Las rutas de las carpetas están al inicio de cada script; edítalas o pásalas como
> argumento: `python preparar_dataset.py "C:\ruta\a\originales"`.

## Licencias
- **Código:** MIT (ver `LICENSE`).
- **Imágenes:** no se incluyen en el repositorio; provienen de fuentes con licencia
  Creative Commons / Dominio Público documentadas en `FUENTES_IMAGENES.md`.
