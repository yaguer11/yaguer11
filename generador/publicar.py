"""Guarda las imágenes generadas y actualiza el README.

GitHub guarda las imágenes en caché unos minutos y a veces sigue mostrando la versión vieja.
Para evitarlo, cada imagen que cambia se guarda con un nombre nuevo (archivo.v2.svg, archivo.v3.svg...),
se actualiza la referencia en README.md y se borra la versión anterior. Si una imagen no cambió, no se toca.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
README = RAIZ / "README.md"
REF = re.compile(r"assets/[A-Za-z0-9_./-]+\.(?:svg|png)")


def base_de(ref):
    """'assets/card-mas-v2-light.svg' o 'assets/card-mas-light.v3.svg' -> ('assets/card-mas-light', 3)."""
    sin_ext = ref.rsplit(".", 1)[0]
    m = re.search(r"\.v(\d+)$", sin_ext)
    version = int(m.group(1)) if m else 0
    sin_ext = re.sub(r"\.v\d+$", "", sin_ext)
    sin_ext = re.sub(r"-v\d+(?=-|$)", "", sin_ext)   # nombres viejos: header-light-v5, card-residuos-v3-demo-light
    return sin_ext, version


def publicar(archivos):
    """archivos: {ruta base: (bytes, extensión)}. Devuelve la lista de cambios."""
    texto = README.read_text(encoding="utf-8")
    refs = {}
    for ref in set(REF.findall(texto)):
        base, version = base_de(ref)
        refs.setdefault(base, []).append((version, ref))
    cambios, sin_usar = [], []
    for base, (contenido, ext) in sorted(archivos.items()):
        actuales = sorted(refs.get(base, []))
        if not actuales:
            sin_usar.append(base)
            continue
        version, ref = actuales[-1]
        archivo = RAIZ / ref
        if archivo.exists() and archivo.read_bytes() == contenido:
            continue
        nueva = f"{base}.v{version + 1}.{ext}"
        (RAIZ / nueva).parent.mkdir(parents=True, exist_ok=True)
        (RAIZ / nueva).write_bytes(contenido)
        for _, vieja in actuales:
            texto = texto.replace(vieja, nueva)
            if (RAIZ / vieja).exists() and vieja != nueva:
                (RAIZ / vieja).unlink()
        cambios.append(f"{ref}  ->  {nueva}")
    README.write_text(texto, encoding="utf-8")
    return cambios, sin_usar
