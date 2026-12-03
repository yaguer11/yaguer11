"""Regenera las imágenes del perfil y actualiza el README.

Uso (desde la carpeta del repo):
    python generador/generar.py              -> textos, tarjetas, encabezado y tecnologías
    python generador/generar.py --capturas   -> además, los carruseles y las capturas con marco

Después revisá los cambios con `git status` y subilos con git add / commit / push.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import diseno  # noqa: E402
from publicar import publicar  # noqa: E402


def main():
    archivos = diseno.generar()
    if "--capturas" in sys.argv:
        import capturas
        archivos.update(capturas.generar())
    cambios, sin_usar = publicar(archivos)
    if cambios:
        print("Imágenes actualizadas:")
        for c in cambios:
            print("  ", c)
    else:
        print("No hubo cambios: todas las imágenes ya estaban al día.")
    if sin_usar:
        print("\nGeneradas pero no usadas en el README (no se guardaron):")
        for s in sin_usar:
            print("  ", s)


if __name__ == "__main__":
    main()
