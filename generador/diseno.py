"""Dibuja los SVG del perfil (encabezado, tarjetas, tecnologías, botones) en versión clara y oscura.

No hace falta tocar este archivo para cambiar textos: eso está en textos.py.
Devuelve un diccionario {ruta base: contenido}; publicar.py se encarga de guardarlos.
"""
from html import escape as e
from pathlib import Path

from PIL import ImageFont

import textos as T

TIPOS = Path(__file__).parent / "tipografia"
_F = ImageFont.truetype(str(TIPOS / "DejaVuSans.ttf"), 16)
_FB = ImageFont.truetype(str(TIPOS / "DejaVuSans-Bold.ttf"), 16)


def ancho(texto, negrita=False):
    """Ancho aproximado del texto a 16 px (DejaVu es algo más ancha que las fuentes del sistema: sobra margen)."""
    return (_FB if negrita else _F).getlength(texto) * 0.93


SANS = "-apple-system, 'Segoe UI', 'Helvetica Neue', Ubuntu, 'DejaVu Sans', Arial, sans-serif"

TEMAS = {
    "light": dict(bg="#ffffff", border="#e6e8eb", fg="#111418", muted="#5b6270",
                  line="#111418", pill_bg="#111418", pill_fg="#ffffff", soft="#f4f5f7"),
    "dark": dict(bg="#0d1117", border="#2a313c", fg="#f0f3f6", muted="#9aa3af",
                 line="#f0f3f6", pill_bg="#f0f3f6", pill_fg="#0d1117", soft="#161b22"),
}

# Íconos de línea (trazos de Lucide, licencia ISC), en una grilla de 24x24
ICONOS = {
    "monitor": '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "server": '<rect width="20" height="8" x="2" y="2" rx="2"/><rect width="20" height="8" x="2" y="14" rx="2"/><path d="M6 6h.01M6 18h.01"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
    "sparkles": '<path d="M12 3l1.9 5.6 5.6 1.9-5.6 1.9L12 18l-1.9-5.6-5.6-1.9 5.6-1.9Z"/><path d="M19 3v4M17 5h4"/>',
    "cloud": '<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "cart": '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
    "landmark": '<path d="M3 22h18M6 18v-7M10 18v-7M14 18v-7M18 18v-7"/><path d="M12 2l8 5H4Z"/>',
    "bot": '<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2M20 14h2M15 13v2M9 13v2"/>',
    "code": '<path d="m18 16 4-4-4-4M6 8l-4 4 4 4M14.5 4l-5 16"/>',
    "face": '<path d="M3 7V5a2 2 0 0 1 2-2h2M17 3h2a2 2 0 0 1 2 2v2M21 17v2a2 2 0 0 1-2 2h-2M7 21H5a2 2 0 0 1-2-2v-2"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9h.01M15 9h.01"/>',
    "wallet": '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    "broom": '<path d="m16 22-1-4"/><path d="M19 13.99a1 1 0 0 0 1-1V12a2 2 0 0 0-2-2h-3a1 1 0 0 1-1-1V4a2 2 0 0 0-4 0v5a1 1 0 0 1-1 1H6a2 2 0 0 0-2 2v.99a1 1 0 0 0 1 1"/><path d="M5 14h14l1.973 6.767A1 1 0 0 1 20 22H4a1 1 0 0 1-.973-1.233z"/><path d="m8 22 1-4"/>',
    "phone": '<rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/>',
    "cube": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
    "grid": '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
}


def icono(nombre, x, y, tam, color, trazo=1.6):
    s = tam / 24
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" '
            f'stroke-width="{trazo / s:.2f}" stroke-linecap="round" stroke-linejoin="round">{ICONOS[nombre]}</g>')


def svg(w, h, cuerpo, titulo, estilo_extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(titulo)}"><title>{e(titulo)}</title>'
            f'<style>.f{{font-family:{SANS}}}'
            '.in{animation:in .7s ease-out backwards}'
            '@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}'
            f'{estilo_extra}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{cuerpo}</svg>')


# ---------------------------------------------------------------- encabezado
def encabezado(t):
    W, H = 1200, 400
    E = T.ENCABEZADO
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="{t["bg"]}" stroke="{t["border"]}"/>',
         f'<text class="f in" x="64" y="118" font-size="46" font-weight="600" letter-spacing="-1" fill="{t["fg"]}">{e(E["nombre"])}</text>']
    for i, ln in enumerate(E["descripcion"]):
        b.append(f'<text class="f in" style="animation-delay:.15s" x="64" y="{168 + i*30}" font-size="19" fill="{t["muted"]}">{e(ln)}</text>')
    pw = ancho(E["boton"], True) * 1.06 + 84
    b.append(f'<g class="in" style="animation-delay:.3s"><rect x="64" y="272" width="{pw:.0f}" height="52" rx="12" fill="{t["pill_bg"]}"/>'
             f'<text class="f" x="88" y="304" font-size="17" font-weight="500" fill="{t["pill_fg"]}">{e(E["boton"])}</text>'
             f'<g class="arrow"><path d="M{64+pw-42:.0f} 298h16M{64+pw-32:.0f} 292l6 6-6 6" fill="none" stroke="{t["pill_fg"]}" '
             f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    b.append(f'<text class="f in" style="animation-delay:.4s" x="64" y="360" font-size="14" fill="{t["muted"]}">{e(E["pie"])}</text>')

    cols = [760, 900, 1040]
    for fila, (items, y0) in enumerate(((E["grilla_arriba"], 56), (E["grilla_abajo"], 246))):
        for i, (ic, a, c) in enumerate(items):
            d = .25 + fila * .35 + i * .08
            b.append(f'<g class="in" style="animation-delay:{d:.2f}s">'
                     + icono(ic, cols[i] - 16, y0 - 4, 32, t["line"])
                     + f'<text class="f" x="{cols[i]}" y="{y0+62}" text-anchor="middle" font-size="17" font-weight="500" fill="{t["fg"]}">{e(a)}</text>'
                     + f'<text class="f" x="{cols[i]}" y="{y0+86}" text-anchor="middle" font-size="15" fill="{t["muted"]}">{e(c)}</text></g>')
    # divisor con etiqueta centrada; las líneas se ajustan al largo del texto
    medio = ancho(E["divisor"], True) * 1.0 / 2 + 18
    x1, x2 = 900 - medio, 900 + medio
    largo = round(x1 - 690)
    b.append(f'<g class="in" style="animation-delay:.55s">'
             f'<path class="draw" d="M690 200H{x1:.0f}" stroke="{t["line"]}" stroke-width="2"/>'
             f'<text class="f" x="900" y="206" text-anchor="middle" font-size="16" font-weight="500" fill="{t["fg"]}">{e(E["divisor"])}</text>'
             f'<path class="draw" d="M{x2:.0f} 200H1110" stroke="{t["line"]}" stroke-width="2"/></g>')
    estilo = ('.arrow{animation:nudge 2.4s ease-in-out infinite}'
              '@keyframes nudge{0%,60%,100%{transform:translateX(0)}75%{transform:translateX(4px)}}'
              f'.draw{{stroke-dasharray:{largo};animation:draw 1s .6s ease-out backwards}}'
              f'@keyframes draw{{from{{stroke-dashoffset:{largo}}}to{{stroke-dashoffset:0}}}}')
    return svg(W, H, "".join(b), f'{E["nombre"]} — {E["descripcion"][0]}', estilo)


# ---------------------------------------------------------------- divisor de sección
def divisor(t, texto):
    W, H = 1200, 70
    medio = (len(texto) * 11 + 40) / 2
    b = (f'<path d="M40 36H{600 - medio:.0f}" stroke="{t["line"]}" stroke-width="2"/>'
         f'<text class="f" x="600" y="43" text-anchor="middle" font-size="20" font-weight="500" fill="{t["fg"]}">{e(texto)}</text>'
         f'<path d="M{600 + medio:.0f} 36H1160" stroke="{t["line"]}" stroke-width="2"/>')
    return svg(W, H, b, texto)


# ---------------------------------------------------------------- tarjetas
def _estados(t, estados, y):
    out, x = [], 600 - 40
    for clave in reversed(estados):
        texto, color = T.ESTADOS[clave]
        w = ancho(texto) * 0.9 + (30 if color else 22)
        x -= w
        out.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{t["soft"]}" stroke="{t["border"]}"/>')
        tx = x + 13
        if color:
            out.append(f'<circle cx="{x+14:.0f}" cy="{y+15}" r="4" fill="{color}"/>')
            tx = x + 24
        out.append(f'<text class="f" x="{tx:.0f}" y="{y+20}" font-size="14" fill="{t["muted"]}">{e(texto)}</text>')
        x -= 8
    return out


def tarjeta(t, archivo, icono_, titulo, subtitulo, descripcion, tecnologias, estados, link):
    W, H = 600, 300
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}"/>',
         f'<g class="in">{icono(icono_, 40, 38, 36, t["line"])}</g>']
    b += _estados(t, estados, 40)
    b.append(f'<text class="f in" style="animation-delay:.1s" x="40" y="128" font-size="30" font-weight="600" letter-spacing="-.5" fill="{t["fg"]}">{e(titulo)}</text>')
    if subtitulo:
        b.append(f'<text class="f in" style="animation-delay:.1s" x="40" y="156" font-size="15" fill="{t["muted"]}">{e(subtitulo)}</text>')
    y, paso = (192, 26) if len(descripcion) < 3 else (184, 23)
    if not subtitulo:
        y -= 22
    for ln in descripcion:
        b.append(f'<text class="f in" style="animation-delay:.2s" x="40" y="{y}" font-size="{18 if len(descripcion) < 3 else 17}" '
                 f'fill="{t["fg"]}" fill-opacity=".82">{e(ln)}</text>')
        y += paso
    b.append(f'<path d="M40 248H{W-40}" stroke="{t["border"]}"/>')
    sep, tam = "  ·  ", 15
    lugar = W - 80 - (ancho(link + " →", True) + 24 if link else 0)
    if ancho(sep.join(tecnologias)) * 0.94 > lugar:
        sep = " · "
        hace_falta = ancho(sep.join(tecnologias)) * 0.94
        if hace_falta > lugar:
            tam = max(12, int(15 * lugar / hace_falta * 10) / 10)
    b.append(f'<text class="f" x="40" y="276" font-size="{tam}" fill="{t["muted"]}">{e(sep.join(tecnologias))}</text>')
    if link:
        b.append(f'<text class="f" x="{W-40}" y="276" text-anchor="end" font-size="15" font-weight="500" fill="{t["fg"]}">{e(link)} →</text>')
    return svg(W, H, "".join(b), f"{titulo} — {' '.join(descripcion)}")


def tarjeta_con_botones(t, archivo, icono_, titulo, subtitulo, descripcion, tecnologias, estados, botones):
    """Tarjeta en tres piezas: cuerpo + dos mitades de la base, cada una con un botón (link propio en el README)."""
    W, ALTO, BASE, R = 600, 246, 54, 18
    top = [f'<path d="M1 {ALTO}V{R+1}a{R} {R} 0 0 1 {R} -{R}H{W-R-1}a{R} {R} 0 0 1 {R} {R}V{ALTO}Z" fill="{t["bg"]}"/>',
           f'<path d="M1 {ALTO}V{R+1}a{R} {R} 0 0 1 {R} -{R}H{W-R-1}a{R} {R} 0 0 1 {R} {R}V{ALTO}" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>',
           f'<g class="in">{icono(icono_, 40, 30, 34, t["line"])}</g>']
    top += _estados(t, estados, 32)
    top.append(f'<text class="f in" style="animation-delay:.1s" x="40" y="112" font-size="30" font-weight="600" letter-spacing="-.5" fill="{t["fg"]}">{e(titulo)}</text>')
    top.append(f'<text class="f in" style="animation-delay:.1s" x="40" y="139" font-size="15" fill="{t["muted"]}">{e(subtitulo)}</text>')
    y = 168
    for ln in descripcion:
        top.append(f'<text class="f in" style="animation-delay:.2s" x="40" y="{y}" font-size="17" fill="{t["fg"]}" fill-opacity=".82">{e(ln)}</text>')
        y += 22
    top.append(f'<text class="f" x="40" y="{ALTO-4}" font-size="14" fill="{t["muted"]}">{e(" · ".join(tecnologias))}</text>')
    piezas = {"": svg(W, ALTO, "".join(top), f"{titulo} — {' '.join(descripcion)}")}

    mitad = W // 2
    for i, (sufijo, bic, texto) in enumerate(botones):
        if i == 0:   # mitad izquierda
            borde = f'M1 0V{BASE-R-1}a{R} {R} 0 0 0 {R} {R}H{mitad}'
            relleno = f'M1 0V{BASE-R-1}a{R} {R} 0 0 0 {R} {R}H{mitad}V0Z'
        else:        # mitad derecha
            borde = f'M0 {BASE-1}H{mitad-R-1}a{R} {R} 0 0 0 {R} -{R}V0'
            relleno = f'M0 {BASE-1}H{mitad-R-1}a{R} {R} 0 0 0 {R} -{R}V0H0Z'
        bw = ancho(texto) * 0.92 + 64
        bx = round(mitad - 6 - bw) if i == 0 else 6   # el par queda centrado en la tarjeta
        cuerpo = (f'<path d="{relleno}" fill="{t["bg"]}"/>'
                  f'<path d="{borde}" fill="none" stroke="{t["border"]}" stroke-width="1.5"/>'
                  f'<rect x="{bx}" y="6" width="{bw:.0f}" height="34" rx="17" fill="{t["soft"]}" stroke="{t["border"]}"/>'
                  + icono(bic, bx + 13, 15, 16, t["fg"], 1.6)
                  + f'<text class="f" x="{bx+36}" y="28" font-size="14" font-weight="500" fill="{t["fg"]}">{e(texto)} →</text>')
        piezas["-" + sufijo] = svg(mitad, BASE, cuerpo, texto)
    return piezas


# ---------------------------------------------------------------- tecnologías
def tecnologias(t):
    W, X0, ETIQ, PAD = 1200, 48, 250, 36
    y, filas, n = PAD, [], 0
    extra = f"  ·  {T.ETIQUETA_ENSENO}"
    for ic, cat, items in T.TECNOLOGIAS:
        x, ly = X0 + ETIQ, y
        bloque = [f'<g class="in" style="animation-delay:{n*0.06:.2f}s">' + icono(ic, X0, y + 6, 24, t["line"])
                  + f'<text class="f" x="{X0+38}" y="{y+25}" font-size="18" font-weight="600" fill="{t["fg"]}">{e(cat)}</text></g>']
        for nombre, color, ensena in items:
            pw = ancho(nombre, ensena) + (ancho(extra) if ensena else 0) + (32 if color else 15) + 16
            if x + pw > W - X0:
                x, ly = X0 + ETIQ, ly + 50
            n += 1
            fill, stroke, fg = (t["pill_bg"], t["pill_bg"], t["pill_fg"]) if ensena else (t["soft"], t["border"], t["fg"])
            g = [f'<g class="in" style="animation-delay:{0.1 + n*0.03:.2f}s">',
                 f'<rect x="{x:.0f}" y="{ly}" width="{pw:.0f}" height="38" rx="19" fill="{fill}" stroke="{stroke}"/>']
            tx = x + 15
            if color:
                g.append(f'<circle cx="{x+19:.0f}" cy="{ly+19}" r="5" fill="{color}"/>')
                tx = x + 32
            if ensena:
                g.append(f'<text class="f" x="{tx:.0f}" y="{ly+25}" font-size="16" font-weight="600" fill="{fg}">{e(nombre)}'
                         f'<tspan font-weight="400" fill-opacity=".7">{e(extra)}</tspan></text>')
            else:
                g.append(f'<text class="f" x="{tx:.0f}" y="{ly+25}" font-size="16" fill="{fg}">{e(nombre)}</text>')
            bloque.append("".join(g) + "</g>")
            x += pw + 10
        y = ly + 38 + 26
        filas.append("".join(bloque))
        if cat != T.TECNOLOGIAS[-1][1]:
            filas.append(f'<path d="M{X0} {y-13}H{W-X0}" stroke="{t["border"]}"/>')
            y += 13
    H = y - 26 + PAD
    cuerpo = f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="20" fill="{t["bg"]}" stroke="{t["border"]}"/>' + "".join(filas)
    return svg(W, H, cuerpo, "Tecnologías: " + ", ".join(i[0] for _, _, its in T.TECNOLOGIAS for i in its))


# ---------------------------------------------------------------- botones de contacto
def boton(t, ic, texto):
    W, H = 260, 64
    b = (f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{t["pill_bg"]}"/>'
         + icono(ic, 28, 20, 24, t["pill_fg"])
         + f'<text class="f" x="66" y="39" font-size="18" font-weight="500" fill="{t["pill_fg"]}">{e(texto)}</text>'
         + f'<path d="M210 32h16M220 26l6 6-6 6" fill="none" stroke="{t["pill_fg"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(W, H, b, texto)


def generar():
    """Devuelve {ruta base dentro del repo (sin extensión): contenido SVG}."""
    out = {}
    for tema, t in TEMAS.items():
        out[f"assets/header-{tema}"] = encabezado(t)
        for archivo, texto in T.DIVISORES.items():
            out[f"assets/{archivo}-{tema}"] = divisor(t, texto)
        for c in T.TARJETAS:
            out[f"assets/card-{c['archivo']}-{tema}"] = tarjeta(t, **{k: v for k, v in c.items() if k != "icono"}, icono_=c["icono"])
        c = T.TARJETA_CON_BOTONES
        piezas = tarjeta_con_botones(t, **{k: v for k, v in c.items() if k != "icono"}, icono_=c["icono"])
        for sufijo, contenido in piezas.items():
            out[f"assets/card-{c['archivo']}{sufijo}-{tema}"] = contenido
        out[f"assets/tech-{tema}"] = tecnologias(t)
        for archivo, ic, texto in T.BOTONES_CONTACTO:
            out[f"assets/{archivo}-{tema}"] = boton(t, ic, texto)
    return {k: (v.encode("utf-8"), "svg") for k, v in out.items()}
