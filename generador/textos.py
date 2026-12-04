"""TEXTOS DEL PERFIL — este es el archivo que tenés que editar.

Cambiá lo que quieras acá y después ejecutá, desde la carpeta del repo:

    python generador/generar.py

Las tarjetas y botones se redimensionan solos según el largo del texto.
"""

# ---------------------------------------------------------------- encabezado
ENCABEZADO = {
    "nombre": "Germán Muñoz",
    # Hasta 3 líneas. Cada una tiene que entrar en la columna izquierda (unos 58 caracteres).
    "descripcion": [
        "Desarrollador full-stack. Construyo software que está",
        "en producción para comercios, clubes y la universidad:",
        "tiendas online, pagos, sistemas de gestión y agentes de IA.",
    ],
    "boton": "Ver mi LinkedIn",          # el encabezado entero abre el link del README
    "pie": "Villa Mercedes, San Luis · Analista Universitario en Sistemas · JTP en UNViMe",
    "divisor": "Mi stack",                # texto entre las dos filas de la grilla de la derecha
    # Grilla de la derecha: (ícono, título, detalle). Íconos disponibles: ver ICONOS en diseno.py
    "grilla_arriba": [("monitor", "Frontend", "React · Next.js"),
                      ("server", "Backend", "Node · Express"),
                      ("database", "Datos", "SQL · MongoDB")],
    "grilla_abajo": [("sparkles", "IA aplicada", "LangGraph · RAG"),
                     ("cloud", "Cloud", "AWS · CI/CD"),
                     ("shield", "Calidad", "Playwright · Jest")],
}

# ---------------------------------------------------------------- títulos de sección
DIVISORES = {
    "div-proyectos": "Proyectos destacados",
    "div-tecnologias": "Tecnologías",
    "div-contacto": "Hablemos",
}

# ---------------------------------------------------------------- etiquetas de estado
# clave: (texto, color del punto o None)
ESTADOS = {
    "prod": ("En producción", "#16a34a"),
    "uso": ("En uso", "#16a34a"),
    "app": ("App publicada", "#16a34a"),
    "inv": ("Investigación", "#d97706"),
    "priv": ("Código privado", None),
    "pub": ("Repositorio público", "#2563eb"),
    "demo": ("Demo online", "#2563eb"),
}

# ---------------------------------------------------------------- tarjetas de proyectos
# archivo: nombre base del SVG (card-<archivo>-light/dark)
# descripcion: 2 o 3 líneas (unos 48 caracteres por línea)
# link: texto del link de abajo a la derecha, o None. El destino del link se define en el README.
TARJETAS = [
    dict(archivo="simplebuy", icono="cart", titulo="SimpleBuy", subtitulo="CompilingSL · equipo de 5",
         descripcion=["Tiendas online y pedidos para comercios y",
                      "gastronomía, con una tienda por subdominio."],
         tecnologias=["React", "Node.js", "MongoDB", "MercadoPago", "AWS"],
         estados=["prod", "priv"], link="simplebuy.com.ar"),
    dict(archivo="club", icono="landmark", titulo="Club Judicial", subtitulo="Práctica profesional · equipo de 5",
         descripcion=["Gestión de socios: cuotas, deudas, pagos online,",
                      "alquileres de instalaciones y notificaciones."],
         tecnologias=["Node.js", "MySQL", "React", "Playwright"],
         estados=["prod", "priv"], link=None),
    dict(archivo="mamde", icono="bot", titulo="MAMDE · Agentes de IA", subtitulo="Proyecto final · UNViMe",
         descripcion=["Agentes que arman datasets desde SIU-Guaraní",
                      "y explican el riesgo de abandono en primer año."],
         tecnologias=["Python", "LangGraph", "LLM local", "RAG", "FastAPI"],
         estados=["inv", "priv"], link=None),
    dict(archivo="unvimecode", icono="code", titulo="UNViMe Code", subtitulo="IDE académico · UNViMe",
         descripcion=["IDE web que compila y ejecuta C/C++ en el",
                      "navegador, con cursos, trabajos y entregas."],
         tecnologias=["TypeScript", "Next.js", "tRPC", "Prisma", "Wasm"],
         estados=["uso", "priv"], link=None),
    dict(archivo="asistencia", icono="face", titulo="Asistencia facial", subtitulo="Proyecto propio · cátedra AED I",
         descripcion=["Toma asistencia reconociendo la cara del alumno,",
                      "100 % local, y la carga en Google Sheets."],
         tecnologias=["Python", "OpenCV", "DeepFace", "Sheets API"],
         estados=["uso", "priv"], link=None),
    dict(archivo="mieconomia", icono="wallet", titulo="Mi Economía", subtitulo="Proyecto propio",
         descripcion=["App web para registrar gastos y ahorros",
                      "y verlos en gráficos, con autenticación."],
         tecnologias=["React", "Supabase", "Tailwind", "Recharts"],
         estados=["uso", "pub"], link="Ver demo"),
    dict(archivo="mas", icono="grid", titulo="Más proyectos", subtitulo="github.com/yaguer11",
         descripcion=["Compilador a x86-64, líneas de tiempo 3D,",
                      "concurrencia en Python y más proyectos."],
         tecnologias=["Java", "Three.js", "Python"],
         estados=[], link="Ver todos"),
]

# Tarjeta con dos botones (cada botón es una imagen aparte con su propio link en el README)
TARJETA_CON_BOTONES = dict(
    archivo="residuos", icono="leaf", titulo="Barrido y Recolección VM", subtitulo="Proyecto propio",
    descripcion=["Demo 3D de alertas vecinales que llevó a la PWA",
                 "real de Villa Mercedes: horarios de barrido y",
                 "recolección por barrio, con avisos push gratis."],
    tecnologias=["Three.js", "PWA", "Firebase Cloud Messaging", "Netlify Functions"],
    estados=["app", "demo"],
    botones=[("demo", "cube", "Ver demo 3D"), ("app", "phone", "Ver app")],
)

# ---------------------------------------------------------------- tecnologías
# (nombre, color del punto o None, ¿lo enseñás?)
TECNOLOGIAS = [
    ("code", "Lenguajes", [("C", "#5c6bc0", True), ("Java", "#e76f00", True), ("JavaScript", "#e5c100", False),
                           ("TypeScript", "#3178c6", False), ("Python", "#3776ab", False), ("HTML y CSS", "#e34f26", False)]),
    ("monitor", "Frontend", [("React", "#149eca", False), ("Next.js", None, False), ("Material UI", "#007fff", False),
                             ("Tailwind CSS", "#06b6d4", False), ("Three.js", None, False)]),
    ("server", "Backend", [("Node.js", "#5fa04e", False), ("Express", None, False), ("FastAPI", "#009688", False),
                           ("Prisma", "#5a67d8", False), ("tRPC", "#398ccb", False)]),
    ("database", "Bases de datos", [("MySQL", "#4479a1", False), ("PostgreSQL", "#4169e1", False),
                                    ("MongoDB", "#47a248", False), ("Supabase", "#3ecf8e", False)]),
    ("sparkles", "IA y datos", [("LangGraph", "#2f9e8f", False), ("LLM locales · Ollama", None, False), ("RAG", "#a855f7", False),
                                ("Pandas", "#e70488", False), ("scikit-learn", "#f7931e", False), ("OpenCV · DeepFace", "#5c3ee8", False)]),
    ("cloud", "Herramientas", [("Git y GitHub", "#f05032", False), ("Docker", "#2496ed", False), ("AWS", "#ff9900", False),
                               ("GitHub Actions", "#2088ff", False), ("Playwright", "#2ead33", False), ("Jest", "#c21325", False)]),
]
ETIQUETA_ENSENO = "enseño"

# ---------------------------------------------------------------- botones de contacto
BOTONES_CONTACTO = [("btn-linkedin", "linkedin", "LinkedIn"), ("btn-email", "mail", "Email")]
