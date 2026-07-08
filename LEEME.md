# Cómo construir el dataset (paso a paso)

Personaje objetivo: **Diablo Huma / Aya Uma**. Meta: 20–30 imágenes.

## Paso 0 — Requisitos (una sola vez)
```
pip install pillow requests
ollama pull llava
```
(Ollama ya lo tienes instalado; solo asegúrate de que esté corriendo.)

## Paso 1 — Reunir imágenes
Pon todas las imágenes (tus fotos + las descargadas con licencia libre) en la carpeta:
```
dataset_diablohuma/originales/
```
Guía de fuentes y licencias: ver `FUENTES_IMAGENES.md`.

## Paso 2 — Procesar a 1024×1024
```
cd dataset_diablohuma
python preparar_dataset.py
```
Genera las imágenes recortadas y renombradas en `train/`.

## Paso 3 — Etiquetar con LLaVA (Ollama)
```
python etiquetar_ollama.py
```
Crea un `.txt` por imagen con la descripción + la palabra de activación (`ayahuma`).
**Revisa los .txt a mano** y corrige errores (paso "Revisión y corrección manual" de la tesis).

## Paso 4 — Entrenar
Apunta AI Toolkit a la carpeta `dataset_diablohuma/train/` (imágenes + .txt juntos).
Usa `ayahuma` como trigger word en tus prompts al generar.

## Estructura final
```
dataset_diablohuma/
├─ originales/        (fotos crudas, cualquier tamaño)
├─ train/            <- ESTA carpeta va a AI Toolkit
│   ├─ diablohuma_001.png
│   ├─ diablohuma_001.txt
│   └─ ...
├─ preparar_dataset.py
├─ etiquetar_ollama.py
├─ FUENTES_IMAGENES.md
└─ LEEME.md
```
