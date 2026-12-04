"""Arma las imágenes de las capturas: marcos de navegador, la composición de Asistencia y los carruseles animados.

Las capturas originales están en generador/fuentes/ (las que tienen datos personales ya vienen pixeladas).
Para cambiar o sumar una captura: reemplazá el archivo en fuentes/ o editá las listas de abajo.
Devuelve {ruta base: (contenido, extensión)}; publicar.py se encarga de guardarlos.
"""
import base64
import io
from html import escape as e
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

FUENTES = Path(__file__).parent / "fuentes"
W, H, BARRA, R = 1200, 600, 36, 18
CW, CH = W, H - BARRA
QUIETA, DESLIZA = 3.2, 0.7   # segundos que queda cada captura / que tarda en pasar a la siguiente
SANS = "'Bricolage Grotesque', -apple-system, 'Segoe UI', 'Helvetica Neue', Ubuntu, Arial, sans-serif"

# ---------------------------------------------------------------- qué se genera
MARCOS = [  # captura fija dentro de un marco de navegador: (fuente, salida, tema)
    ("club-inicio.jpg", "club-inicio", "light"),
    ("mieconomia-resumen.jpg", "mieconomia-resumen", "light"),
]

CARRUSELES = [  # (salida, [fuentes], tema, texto alternativo)
    ("simplebuy-carrusel", ["simplebuy-1-portada.png", "simplebuy-2-pedidos.png", "simplebuy-3-diseno.png"],
     "light", "SimpleBuy: portada, pedidos y diseño de la tienda"),
    ("unvimecode-carrusel-light", ["unvimecode-1-portada-claro.png", "unvimecode-2-ide-claro.png", "unvimecode-3-cursos.png"],
     "light", "UNViMe Code: portada, IDE y cursos"),
    ("unvimecode-carrusel-dark", ["unvimecode-1-portada-oscuro.png", "unvimecode-2-ide-oscuro.png", "unvimecode-3-cursos.png"],
     "dark", "UNViMe Code: portada, IDE y cursos"),
    ("mamde-carrusel", ["mamde-1-agentes.png", "mamde-2-login.png"], "light", "MAMDE: elegir agente e ingreso"),
]

# Carrusel de Gestión de residuos: primero la demo 3D, después la app en el celular
RESIDUOS_DEMO = [("residuos-1-escena.png", "Simulación 3D: vecinos reciben la alerta en el celular"),
                 ("residuos-2-alertas.png", "Simulación 3D: alertas de los vecinos y el camión recolector")]
RESIDUOS_DEMO_ETIQUETA = "La idea · Simulación 3D"
RESIDUOS_APP = [  # (fuente, número, título, 2 líneas, texto alternativo)
    ("limpieza-1-inicio.jpg", "01", "Buscá tu barrio",
     ["Elegís tu barrio y sector una vez", "y queda guardado en tu teléfono."],
     "Inicio: buscador de barrios de Villa Mercedes"),
    ("limpieza-2-mi-barrio.jpg", "02", "Mi barrio",
     ["Próximo barrido o recolección,", "horario y días de la semana."],
     "Mi barrio: próximo barrido, recolección y semana"),
    ("limpieza-3-por-dia.jpg", "03", "Por día",
     ["Horarios de barrido y recolección", "ordenados por hora para cada día."],
     "Vista Por día: horarios de barrido y recolección por día"),
]
RESIDUOS_APP_ETIQUETA = "App · Barrido y Recolección VM"
RESIDUOS_APP_PIE = "Avisos push por barrio · Funciona sin conexión"
NAVY, YELLOW, CREAM = "#13233C", "#FDB813", "#FFF1C7"

TEMA = {
    "light": dict(bar="#eceef1", url="#ffffff", border="#d0d5db", dot="#111418",
                  bar_rgb=(236, 238, 241), url_rgb=(255, 255, 255), border_rgb=(208, 213, 219)),
    "dark": dict(bar="#1c2128", url="#2d333b", border="#30363d", dot="#f0f3f6",
                 bar_rgb=(28, 33, 40), url_rgb=(45, 51, 59), border_rgb=(48, 54, 61)),
}


def abrir(nombre):
    return Image.open(FUENTES / nombre).convert("RGB")


def llenar(img, w, h):
    """Escala para cubrir w x h y recorta (centrado a lo ancho, desde arriba a lo alto)."""
    s = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    izq = (img.width - w) // 2
    return img.crop((izq, 0, izq + w, h))


def b64(img, fmt="JPEG", **kw):
    buf = io.BytesIO()
    img.save(buf, fmt, **kw)
    return base64.b64encode(buf.getvalue()).decode()


def png(img):
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def keyframes(n, ancho_paso):
    total = n * (QUIETA + DESLIZA)
    kf = []
    for i in range(n):
        a = i * (QUIETA + DESLIZA) / total * 100
        b = (i * (QUIETA + DESLIZA) + QUIETA) / total * 100
        kf.append(f"{a:.3f}%,{b:.3f}%{{transform:translateX({-i * ancho_paso}px)}}")
    kf.append(f"100%{{transform:translateX({-n * ancho_paso}px)}}")
    return total, "".join(kf)


def puntos_kf(n, total, activo, inactivo):
    out = []
    for i in range(n):
        a = i * (QUIETA + DESLIZA) / total * 100
        b = (i * (QUIETA + DESLIZA) + QUIETA + DESLIZA / 2) / total * 100
        r = []
        if a > 0:
            r.append(f"0%,{a - 0.01:.3f}%{{{inactivo}}}")
        r.append(f"{a:.3f}%,{b:.3f}%{{{activo}}}")
        if b < 100:
            r.append(f"{b + 0.01:.3f}%,100%{{{inactivo}}}")
        out.append(f"@keyframes d{i}{{{''.join(r)}}}")
    return "".join(out)


# ---------------------------------------------------------------- captura fija con marco de navegador
def marco(fuente, tema):
    t = TEMA[tema]
    img = llenar(abrir(fuente), CW, CH)
    lienzo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ventana = Image.new("RGBA", (W, H), t["bar_rgb"] + (255,))
    d = ImageDraw.Draw(ventana)
    for i, c in enumerate([(255, 95, 87), (254, 188, 46), (40, 200, 64)]):
        cx = 24 + i * 20
        d.ellipse((cx - 6, BARRA / 2 - 6, cx + 6, BARRA / 2 + 6), fill=c + (255,))
    d.rounded_rectangle((W / 2 - 180, 8, W / 2 + 180, BARRA - 8), radius=7, fill=t["url_rgb"] + (255,))
    ventana.paste(img, (0, BARRA))
    mascara = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, W - 1, H - 1), radius=R, fill=255)
    lienzo.paste(ventana, (0, 0), mascara)
    ImageDraw.Draw(lienzo).rounded_rectangle((0, 0, W - 1, H - 1), radius=R, outline=t["border_rgb"] + (255,), width=2)
    return png(lienzo)


# ---------------------------------------------------------------- composición de Asistencia facial
def _ventana_escritorio(fuente, ancho, alto_max=None, barra=28, radio=12):
    img = abrir(fuente)
    img = img.resize((ancho, round(img.height * ancho / img.width)), Image.LANCZOS)
    if alto_max:
        img = img.crop((0, 0, ancho, min(alto_max, img.height)))
    w, h = img.width, img.height + barra
    win = Image.new("RGBA", (w, h), (250, 250, 250, 255))
    d = ImageDraw.Draw(win)
    d.rectangle((0, 0, w, barra), fill=(241, 239, 234, 255))
    for i in range(3):  # controles estilo Windows
        x = w - 18 - i * 30
        if i == 0:
            d.line((x - 5, 9, x + 5, 19), fill=(90, 90, 90), width=2); d.line((x - 5, 19, x + 5, 9), fill=(90, 90, 90), width=2)
        elif i == 1:
            d.rectangle((x - 5, 9, x + 5, 19), outline=(90, 90, 90), width=2)
        else:
            d.line((x - 5, 14, x + 5, 14), fill=(90, 90, 90), width=2)
    win.paste(img, (0, barra))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=radio, fill=255)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); out.paste(win, (0, 0), m)
    ImageDraw.Draw(out).rounded_rectangle((0, 0, w - 1, h - 1), radius=radio, outline=(214, 208, 196, 255), width=1)
    return out


def _con_sombra(lienzo, win, pos, blur=22, desplaz=(0, 14), alfa=70):
    sh = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
    m = Image.new("L", win.size, 0); m.paste(win.split()[3])
    sh.paste((40, 30, 10, alfa), (pos[0] + desplaz[0], pos[1] + desplaz[1]), m)
    lienzo.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    lienzo.alpha_composite(win, pos)


def asistencia():
    fondo = Image.new("RGBA", (W, H))
    arriba, abajo = (246, 243, 236), (232, 225, 210)
    d = ImageDraw.Draw(fondo)
    for y in range(H):
        k = y / H
        d.line((0, y, W, y), fill=tuple(round(arriba[i] + (abajo[i] - arriba[i]) * k) for i in range(3)) + (255,))
    brillo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(brillo).ellipse((700, -200, 1350, 450), fill=(34, 160, 90, 40))
    ImageDraw.Draw(brillo).ellipse((-200, 300, 500, 850), fill=(46, 140, 210, 38))
    fondo.alpha_composite(brillo.filter(ImageFilter.GaussianBlur(80)))
    _con_sombra(fondo, _ventana_escritorio("asistencia-inicio.png", 760), (40, 40))
    _con_sombra(fondo, _ventana_escritorio("asistencia-carga.png", 290), (W - 290 - 40, 28), alfa=60)
    _con_sombra(fondo, _ventana_escritorio("asistencia-camara.png", 480, alto_max=250), (W - 480 - 50, 300))
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, W - 1, H - 1), radius=18, fill=255)
    final = Image.new("RGBA", (W, H), (0, 0, 0, 0)); final.paste(fondo, (0, 0), m)
    ImageDraw.Draw(final).rounded_rectangle((0, 0, W - 1, H - 1), radius=18, outline=(214, 208, 196, 255), width=2)
    return png(final)


# ---------------------------------------------------------------- carrusel con marco de navegador
def carrusel(fuentes, tema, alt):
    t = TEMA[tema]
    n = len(fuentes)
    total, kf = keyframes(n, CW)
    imgs = "".join(f'<image id="s{i}" x="{i * CW}" y="0" width="{CW}" height="{CH}" '
                   f'href="data:image/jpeg;base64,{b64(llenar(abrir(f), CW, CH), quality=84, optimize=True, progressive=True)}"/>'
                   for i, f in enumerate(fuentes))
    imgs += f'<use href="#s0" x="{n * CW}"/>'   # copia de la primera para cerrar el ciclo sin salto
    dx = 22
    x0 = W / 2 - (n - 1) * dx / 2
    puntos = "".join(f'<circle class="dot" cx="{x0 + i * dx:.0f}" cy="{H - 22}" r="5" fill="{t["dot"]}" '
                     f'style="animation:d{i} {total:.2f}s infinite;opacity:{1 if i == 0 else .25}"/>' for i in range(n))
    fondo_puntos = (f'<rect x="{x0 - 18:.0f}" y="{H - 36}" width="{(n - 1) * dx + 36:.0f}" height="28" rx="14" '
                    f'fill="{t["bar"]}" fill-opacity=".85"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(alt)}">
<title>{e(alt)}</title>
<style>
.strip{{animation:slide {total:.2f}s cubic-bezier(.65,0,.35,1) infinite}}
@keyframes slide{{{kf}}}
{puntos_kf(n, total, "opacity:1", "opacity:.25")}
@media (prefers-reduced-motion:reduce){{.strip,.dot{{animation:none!important}}}}
</style>
<defs><clipPath id="win"><rect width="{W}" height="{H}" rx="{R}"/></clipPath>
<clipPath id="content"><rect x="0" y="{BARRA}" width="{CW}" height="{CH}"/></clipPath></defs>
<g clip-path="url(#win)">
<rect width="{W}" height="{H}" fill="{t['bar']}"/>
<circle cx="24" cy="18" r="6" fill="#ff5f57"/><circle cx="44" cy="18" r="6" fill="#febc2e"/><circle cx="64" cy="18" r="6" fill="#28c840"/>
<rect x="420" y="8" width="360" height="20" rx="7" fill="{t['url']}"/>
<g clip-path="url(#content)"><g transform="translate(0 {BARRA})"><g class="strip">{imgs}</g></g></g>
{fondo_puntos}{puntos}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{R}" fill="none" stroke="{t['border']}" stroke-width="2"/>
</svg>'''
    return svg.encode("utf-8")


# ---------------------------------------------------------------- carrusel de residuos: demo 3D → app en el celular
PANT_H = 500
PANT_W = round(PANT_H * 375 / 812)
BISEL = 10
TEL_W, TEL_H = PANT_W + 2 * BISEL, PANT_H + 2 * BISEL
TEL_X, TEL_Y = 190, (H - TEL_H) // 2


def _franja():
    return (f'<rect x="0" y="576" width="{W}" height="24" fill="{YELLOW}"/>'
            + "".join(f'<path d="M{x} 600l24-24h22l-24 24z" fill="{NAVY}"/>' for x in range(-24, W + 24, 46)))


def _diapo_demo(i, fuente, alt):
    data = b64(llenar(abrir(fuente), W, H), "WEBP", quality=80, method=6)
    ancho_etiq = len(RESIDUOS_DEMO_ETIQUETA) * 11 + 48
    return (f'<g transform="translate({i * W} 0)" aria-label="{e(alt)}">'
            f'<image width="{W}" height="{H}" href="data:image/webp;base64,{data}"/>'
            f'<rect x="32" y="30" width="{ancho_etiq}" height="44" rx="22" fill="{NAVY}" fill-opacity=".88"/>'
            f'<text x="56" y="59" font-family="{SANS}" font-size="19" font-weight="700" fill="#ffffff">{e(RESIDUOS_DEMO_ETIQUETA)}</text></g>')


def _diapo_celular(i, fuente, num, titulo, lineas, alt, id_clip):
    img = abrir(fuente)
    if img.width > 600:
        img = img.resize((600, round(img.height * 600 / img.width)), Image.LANCZOS)
    data = b64(img, "WEBP", quality=82, method=6)
    iw, ih = img.size
    s = min(PANT_W / iw, PANT_H / ih)                 # object-fit: contain
    dw, dh = iw * s, ih * s
    dx, dy = TEL_X + BISEL + (PANT_W - dw) / 2, TEL_Y + BISEL + (PANT_H - dh) / 2
    tx = 560
    total = f"{len(RESIDUOS_APP):02d}"
    partes = [
        f'<g transform="translate({i * W} 0)" aria-label="{e(alt)}">',
        f'<rect width="{W}" height="{H}" fill="{CREAM}"/>',
        f'<rect x="{TEL_X + 6}" y="{TEL_Y + 14}" width="{TEL_W}" height="{TEL_H}" rx="40" fill="{NAVY}" opacity=".12"/>',
        f'<rect x="{TEL_X}" y="{TEL_Y}" width="{TEL_W}" height="{TEL_H}" rx="40" fill="{NAVY}"/>',
        f'<clipPath id="{id_clip}"><rect x="{TEL_X + BISEL}" y="{TEL_Y + BISEL}" width="{PANT_W}" height="{PANT_H}" rx="30"/></clipPath>',
        f'<rect x="{TEL_X + BISEL}" y="{TEL_Y + BISEL}" width="{PANT_W}" height="{PANT_H}" rx="30" fill="#ffffff"/>',
        f'<image clip-path="url(#{id_clip})" x="{dx:.1f}" y="{dy:.1f}" width="{dw:.1f}" height="{dh:.1f}" '
        f'preserveAspectRatio="xMidYMid meet" href="data:image/webp;base64,{data}"/>',
        f'<rect x="{TEL_X + TEL_W / 2 - 36:.0f}" y="{TEL_Y + 4}" width="72" height="5" rx="2.5" fill="#2a3b57"/>',
        f'<text x="{tx}" y="128" font-family="{SANS}" font-size="20" font-weight="700" fill="{NAVY}">{e(RESIDUOS_APP_ETIQUETA)}</text>',
        f'<text x="{tx}" y="196" font-family="{SANS}" font-size="18" font-weight="700" fill="{NAVY}" fill-opacity=".55">{num} / {total}</text>',
        f'<text x="{tx}" y="262" font-family="{SANS}" font-size="56" font-weight="800" letter-spacing="-1.5" fill="{NAVY}">{e(titulo)}</text>',
        f'<text x="{tx}" y="500" font-family="{SANS}" font-size="17" fill="{NAVY}" fill-opacity=".7">{e(RESIDUOS_APP_PIE)}</text>',
        _franja(),
    ]
    for k, ln in enumerate(lineas):
        partes.append(f'<text x="{tx}" y="{316 + k * 34}" font-family="{SANS}" font-size="24" fill="{NAVY}" fill-opacity=".8">{e(ln)}</text>')
    partes.append("</g>")
    return "".join(partes)


def residuos():
    grupos = [_diapo_demo(i, f, alt) for i, (f, alt) in enumerate(RESIDUOS_DEMO)]
    grupos += [_diapo_celular(len(RESIDUOS_DEMO) + i, *d, id_clip=f"pant{i}") for i, d in enumerate(RESIDUOS_APP)]
    n = len(grupos)
    total, kf = keyframes(n, W)
    dx = 24
    x0 = W / 2 - (n - 1) * dx / 2
    puntos = "".join(f'<circle class="dot" cx="{x0 + i * dx:.0f}" cy="548" r="6" fill="{YELLOW if i == 0 else "#ffffff"}" '
                     f'fill-opacity="{1 if i == 0 else .45}" style="animation:d{i} {total:.2f}s infinite"/>' for i in range(n))
    fondo_puntos = f'<rect x="{x0 - 20:.0f}" y="533" width="{(n - 1) * dx + 40}" height="30" rx="15" fill="{NAVY}" fill-opacity=".85"/>'
    alt = "Barrido y Recolección VM: de la simulación 3D a la app. " + " · ".join([d[1] for d in RESIDUOS_DEMO] + [d[4] for d in RESIDUOS_APP])
    copia = grupos[0].replace("translate(0 0)", f"translate({n * W} 0)")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(alt)}">
<title>{e(alt)}</title>
<style>
.strip{{animation:slide {total:.2f}s cubic-bezier(.65,0,.35,1) infinite}}
@keyframes slide{{{kf}}}
{puntos_kf(n, total, f"fill:{YELLOW};fill-opacity:1", "fill:#ffffff;fill-opacity:.45")}
@media (prefers-reduced-motion:reduce){{.strip,.dot{{animation:none!important}}}}
</style>
<defs><clipPath id="win"><rect width="{W}" height="{H}" rx="{R}"/></clipPath></defs>
<g clip-path="url(#win)">
<g class="strip">{''.join(grupos)}{copia}</g>
{fondo_puntos}{puntos}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="{R}" fill="none" stroke="#30363d" stroke-opacity=".5" stroke-width="2"/>
</svg>'''
    return svg.encode("utf-8")


def generar():
    out = {}
    for fuente, salida, tema in MARCOS:
        out[f"assets/capturas/{salida}"] = (marco(fuente, tema), "png")
    out["assets/capturas/asistencia-composicion"] = (asistencia(), "png")
    for salida, fuentes, tema, alt in CARRUSELES:
        out[f"assets/capturas/{salida}"] = (carrusel(fuentes, tema, alt), "svg")
    out["assets/capturas/residuos-app-carrusel"] = (residuos(), "svg")
    return out
