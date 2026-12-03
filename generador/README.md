# Generador del perfil

Scripts que dibujan las imágenes del README del perfil: encabezado, tarjetas, tecnologías, botones y capturas. Cada imagen sale en versión clara y oscura.

## Requisitos

- Python 3.10 o más nuevo
- Pillow:

```
pip install -r generador/requirements.txt
```

## Cambiar un texto

1. Abrí **`generador/textos.py`**: ahí están todos los textos (encabezado, tarjetas, estados, tecnologías y botones).
2. Cambiá lo que quieras y guardá.
3. Desde la carpeta del repo ejecutá:

```
python generador/generar.py
```

4. Revisá y subí los cambios:

```
git status
git add -A
git commit -m "Cambio de textos del perfil"
git push
```

El script solo toca las imágenes que cambiaron. Cada una se guarda con un nombre nuevo (`.v2`, `.v3`, …) y el `README.md` se actualiza solo. Así GitHub muestra la versión nueva al instante, sin el problema de la caché.

Los botones, las etiquetas y la fila de tecnologías se ajustan solos al largo del texto. Lo único que tenés que cuidar es que cada línea de descripción de una tarjeta no pase de unos 48 caracteres.

## Cambiar o sumar capturas

- Las capturas originales están en **`generador/fuentes/`**. Las que tenían datos personales ya están pixeladas.
- Qué captura va en cada carrusel se define en **`generador/capturas.py`**: las listas `MARCOS`, `CARRUSELES`, `RESIDUOS_DEMO` y `RESIDUOS_APP`.
- Para regenerarlas:

```
python generador/generar.py --capturas
```

Antes de sumar una captura nueva, fijate que no muestre datos de otras personas: nombres, teléfonos, montos o datos de alumnos.

## Archivos

| Archivo | Qué hace |
|---|---|
| `textos.py` | Todos los textos. **Es el que se edita.** |
| `diseno.py` | Dibuja los SVG: tamaños, colores, íconos y animaciones. |
| `capturas.py` | Marcos de navegador, composición de Asistencia y carruseles. |
| `publicar.py` | Guarda solo lo que cambió, con nombre nuevo, y actualiza el README. |
| `generar.py` | El que se ejecuta. |
| `tipografia/` | Fuente DejaVu, para medir el ancho de los textos igual en cualquier computadora. |

## Los links

Los destinos de los links (LinkedIn, la app, la demo, etc.) no están en las imágenes: están en el `README.md` principal, en los `<a href="...">`. Para cambiar un link, editá el README directamente.
