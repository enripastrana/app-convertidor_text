"""
Generador de documentacion.pdf para CONVERTIDOR TACTICO.
Requiere: pip install fpdf2

Ejecutar: python generar_docs.py
Salida:   documentacion.pdf (mismo directorio)
"""

from fpdf import FPDF, XPos, YPos
import os
import sys
from datetime import date

# ─── Configuracion ────────────────────────────────────────────────────────────
SALIDA = os.path.join(os.path.dirname(__file__), "documentacion.pdf")
HOY = date.today().strftime("%d/%m/%Y")

# Paleta de colores (RGB)
C_NEGRO   = (15, 15, 15)
C_VERDE   = (0, 200, 80)
C_VERDE_O = (0, 140, 55)
C_GRIS_C  = (240, 240, 240)
C_GRIS_M  = (180, 180, 180)
C_GRIS_O  = (80, 80, 80)
C_BLANCO  = (255, 255, 255)
C_AMARILLO= (220, 180, 0)
C_ROJO    = (200, 50, 50)

MARGEN = 18


# ─── Clase PDF personalizada ──────────────────────────────────────────────────

class DocTactico(FPDF):

    def header(self):
        if self.page_no() == 1:
            return
        # Banda superior sutil
        self.set_fill_color(*C_NEGRO)
        self.rect(0, 0, 210, 10, style="F")
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(*C_VERDE)
        self.set_xy(MARGEN, 2)
        self.cell(0, 6, "CONVERTIDOR TACTICO  |  Documentacion Tecnica", align="L")
        self.set_text_color(*C_GRIS_M)
        self.cell(0, 6, f"v1.0  |  {HOY}", align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(4)

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-14)
        self.set_fill_color(*C_NEGRO)
        self.rect(0, self.get_y() - 2, 210, 16, style="F")
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*C_VERDE_O)
        self.cell(0, 10, f"Pag. {self.page_no() - 1}  |  Preparacionismo Digital  |  Uso libre sin restricciones",
                  align="C")

    # ── Helpers de estilo ──────────────────────────────────────────────────────

    def portada(self):
        self.add_page()
        # Fondo negro
        self.set_fill_color(*C_NEGRO)
        self.rect(0, 0, 210, 297, style="F")

        # Banda verde superior
        self.set_fill_color(*C_VERDE_O)
        self.rect(0, 0, 210, 3, style="F")

        # Banda verde inferior
        self.rect(0, 294, 210, 3, style="F")

        # Lineas decorativas
        self.set_draw_color(*C_VERDE_O)
        self.set_line_width(0.3)
        self.line(MARGEN, 55, 210 - MARGEN, 55)
        self.line(MARGEN, 210, 210 - MARGEN, 210)

        # Etiqueta superior
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*C_VERDE_O)
        self.set_xy(MARGEN, 40)
        self.cell(0, 8, "PREPARACIONISMO DIGITAL  //  HERRAMIENTA TACTICA", align="C")

        # Titulo principal
        self.set_font("Helvetica", "B", 38)
        self.set_text_color(*C_VERDE)
        self.set_xy(MARGEN, 65)
        self.cell(0, 18, "CONVERTIDOR", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_font("Helvetica", "B", 30)
        self.set_text_color(*C_BLANCO)
        self.cell(0, 14, "TACTICO", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Subtitulo
        self.set_font("Helvetica", "", 12)
        self.set_text_color(*C_GRIS_M)
        self.set_xy(MARGEN, 116)
        self.cell(0, 8,
                  "Codificacion y comunicacion offline para preparacionistas",
                  align="C")

        # Bloques de caracteristicas
        features = [
            ("BIN / HEX / OCT", "Conversiones numericas"),
            ("MORSE",            "Codigo internacional"),
            ("GPS",              "Coordenadas DD <-> DMS"),
            ("CIFRADO",         "Cesar, ROT13, fuerza bruta"),
            ("NATO",             "Alfabeto fonetico"),
        ]
        y0 = 145
        col_w = (210 - 2 * MARGEN) / len(features)
        for i, (titulo, sub) in enumerate(features):
            x = MARGEN + i * col_w
            self.set_fill_color(*C_VERDE_O)
            self.rect(x + 1, y0, col_w - 2, 22, style="F")
            self.set_font("Helvetica", "B", 8)
            self.set_text_color(*C_NEGRO)
            self.set_xy(x + 1, y0 + 3)
            self.cell(col_w - 2, 5, titulo, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.set_font("Helvetica", "", 6.5)
            self.set_text_color(*C_NEGRO)
            self.set_xy(x + 1, y0 + 10)
            self.cell(col_w - 2, 4, sub, align="C")

        # Datos tecnicos
        specs = [
            ("Lenguaje",     "Python 3.8+"),
            ("Dependencias", "Ninguna (stdlib)"),
            ("Plataformas",  "Windows / Linux / macOS"),
            ("Modo",         "100% offline"),
            ("Licencia",     "Uso libre"),
        ]
        y_specs = 185
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*C_VERDE)
        self.set_xy(MARGEN, y_specs)
        self.cell(0, 7, "ESPECIFICACIONES", align="L",
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_draw_color(*C_VERDE_O)
        self.set_line_width(0.4)
        self.line(MARGEN, self.get_y(), 210 - MARGEN, self.get_y())
        self.ln(3)
        for clave, val in specs:
            self.set_font("Helvetica", "B", 8.5)
            self.set_text_color(*C_GRIS_M)
            self.set_x(MARGEN)
            self.cell(45, 6, clave, align="L")
            self.set_font("Helvetica", "", 8.5)
            self.set_text_color(*C_BLANCO)
            self.cell(0, 6, val, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Fecha / version
        self.set_font("Helvetica", "", 8)
        self.set_text_color(*C_GRIS_O)
        self.set_xy(MARGEN, 278)
        self.cell(0, 6, f"Generado el {HOY}  |  Version 1.0", align="C")

    def titulo_seccion(self, texto, numero=""):
        self.ln(4)
        self.set_fill_color(*C_NEGRO)
        self.rect(MARGEN, self.get_y(), 210 - 2 * MARGEN, 10, style="F")
        self.set_fill_color(*C_VERDE_O)
        self.rect(MARGEN, self.get_y(), 4, 10, style="F")
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(*C_VERDE)
        self.set_x(MARGEN + 7)
        label = f"{numero}  {texto}" if numero else texto
        self.cell(0, 10, label, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def titulo_sub(self, texto):
        self.ln(2)
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(*C_VERDE_O)
        self.set_x(MARGEN)
        self.cell(0, 7, texto, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_draw_color(*C_GRIS_M)
        self.set_line_width(0.2)
        self.line(MARGEN, self.get_y(), 210 - MARGEN, self.get_y())
        self.ln(2)

    def parrafo(self, texto, color=None):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(*(color or C_GRIS_O))
        self.set_x(MARGEN)
        self.multi_cell(0, 5.5, texto, align="J")
        self.ln(2)

    def viñeta(self, items, indent=4):
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(*C_GRIS_O)
        for item in items:
            self.set_x(MARGEN + indent)
            # bullet verde
            self.set_font("Helvetica", "B", 11)
            self.set_text_color(*C_VERDE)
            self.cell(5, 5.5, ">")
            self.set_font("Helvetica", "", 9.5)
            self.set_text_color(*C_GRIS_O)
            self.multi_cell(0, 5.5, item)
        self.ln(1)

    def bloque_codigo(self, lineas, titulo=""):
        if titulo:
            self.set_font("Helvetica", "B", 8)
            self.set_text_color(*C_VERDE_O)
            self.set_x(MARGEN)
            self.cell(0, 5, titulo, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        alto = len(lineas) * 5 + 6
        self.set_fill_color(25, 25, 25)
        self.set_draw_color(*C_VERDE_O)
        self.set_line_width(0.3)
        self.rect(MARGEN, self.get_y(), 210 - 2 * MARGEN, alto, style="FD")
        self.set_font("Courier", "", 8.5)
        self.set_text_color(*C_VERDE)
        y0 = self.get_y() + 3
        for i, ln in enumerate(lineas):
            self.set_xy(MARGEN + 4, y0 + i * 5)
            self.cell(0, 5, ln)
        self.set_y(y0 + len(lineas) * 5 + 2)
        self.ln(3)

    def tabla(self, headers, rows, col_widths=None):
        ancho = 210 - 2 * MARGEN
        if col_widths is None:
            col_widths = [ancho / len(headers)] * len(headers)
        # Cabecera
        self.set_fill_color(*C_NEGRO)
        self.set_text_color(*C_VERDE)
        self.set_font("Helvetica", "B", 9)
        self.set_x(MARGEN)
        for h, w in zip(headers, col_widths):
            self.cell(w, 8, h, border=0, fill=True, align="L")
        self.ln()
        # Filas
        self.set_text_color(*C_GRIS_O)
        self.set_font("Helvetica", "", 9)
        for j, row in enumerate(rows):
            self.set_fill_color(235, 235, 235) if j % 2 == 0 else self.set_fill_color(248, 248, 248)
            self.set_x(MARGEN)
            for val, w in zip(row, col_widths):
                self.cell(w, 7, str(val), border=0, fill=True, align="L")
            self.ln()
        self.ln(3)

    def alerta(self, texto, tipo="info"):
        colores = {
            "info":    (C_VERDE_O,  C_NEGRO, "i "),
            "warning": (C_AMARILLO, C_NEGRO, "! "),
            "danger":  (C_ROJO,     C_BLANCO, "X "),
        }
        borde_c, texto_c, icono = colores.get(tipo, colores["info"])
        y = self.get_y()
        self.set_fill_color(*borde_c)
        self.rect(MARGEN, y, 3, 10, style="F")
        self.set_fill_color(245, 245, 245)
        self.rect(MARGEN + 3, y, 210 - 2 * MARGEN - 3, 10, style="F")
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*C_GRIS_O)
        self.set_xy(MARGEN + 7, y + 2)
        self.cell(0, 6, icono + texto)
        self.ln(12)


# ─── Construccion del documento ───────────────────────────────────────────────

def generar():
    pdf = DocTactico(orientation="P", unit="mm", format="A4")
    # windows-1252 cubre caracteres europeos incluyendo em dash (U+2014 -> 0x97)
    pdf.core_fonts_encoding = "windows-1252"
    pdf.set_margins(MARGEN, 16, MARGEN)
    pdf.set_auto_page_break(auto=True, margin=18)

    # ── PORTADA ────────────────────────────────────────────────────────────────
    pdf.portada()

    # ── PAGINA 2: Indice ───────────────────────────────────────────────────────
    pdf.add_page()
    pdf.titulo_seccion("INDICE DE CONTENIDOS")
    secciones = [
        ("1", "Que hace este script",                       "3"),
        ("2", "Que problema resuelve en la vida real",      "4"),
        ("3", "Como usarlo — Instalacion y ejecucion",      "5"),
        ("4", "Por que esta construido asi",                "7"),
        ("5", "Que hacer despues — Roadmap",               "9"),
        ("A", "Referencia rapida de modulos",              "10"),
    ]
    pdf.set_font("Helvetica", "", 10)
    for num, titulo, pag in secciones:
        pdf.set_x(MARGEN + 4)
        pdf.set_text_color(*C_VERDE_O)
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(10, 8, f"{num}.")
        pdf.set_text_color(*C_GRIS_O)
        pdf.set_font("Helvetica", "", 10)
        pdf.cell(130, 8, titulo)
        pdf.set_text_color(*C_GRIS_M)
        pdf.set_font("Helvetica", "", 9)
        pdf.cell(0, 8, f"pag. {pag}", align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # ── SECCION 1: Que hace ────────────────────────────────────────────────────
    pdf.add_page()
    pdf.titulo_seccion("QUE HACE ESTE SCRIPT", "1")

    pdf.parrafo(
        "CONVERTIDOR TACTICO es una herramienta de terminal que convierte y codifica "
        "datos digitales en multiples formatos dentro de un menu interactivo con "
        "diseno visual tipo consola tactica. Todo el procesamiento ocurre localmente, "
        "sin conexion a internet, sin cuentas y sin servicios externos."
    )

    pdf.titulo_sub("Modulos disponibles")
    pdf.tabla(
        ["Modulo", "Operaciones disponibles"],
        [
            ["Conversiones Numericas", "Decimal - Binario - Hexadecimal - Octal (todas a la vez)"],
            ["Texto <-> Codigo",       "Morse, Binario por caracter, Base64, Tabla ASCII"],
            ["Coordenadas GPS",        "Decimal (DD) <-> Grados Min Seg (DMS), lat+lon completo"],
            ["Cifrado Basico",         "Cifrado Cesar, ROT13, Fuerza bruta (25 desplazamientos)"],
            ["Alfabeto Fonetico NATO", "Texto a Alpha-Bravo-Charlie, tabla de referencia"],
        ],
        col_widths=[52, 120]
    )

    pdf.titulo_sub("Entradas y salidas")
    pdf.parrafo(
        "El usuario ingresa datos por teclado en respuesta a prompts. "
        "Los resultados se muestran en pantalla con codigo de colores: "
        "verde para valores, amarillo para opciones de menu, cyan para prompts de entrada, "
        "rojo para errores. No se escriben archivos de forma automatica."
    )

    pdf.titulo_sub("Manejo de casos extremos")
    pdf.viñeta([
        "Caracteres sin equivalente Morse se marcan como [X?] sin detener la ejecucion.",
        "Coordenadas GPS fuera de rango (lat > 90, lon > 180) son rechazadas con mensaje claro.",
        "Minutos >= 60 o segundos >= 60 en formato DMS son detectados y reportados.",
        "Texto no-ASCII en conversion binaria genera advertencia sobre grupos de bits variables.",
        "Base64 invalido captura ValueError y UnicodeDecodeError con mensaje especifico.",
        "Ctrl+C en cualquier punto del menu sale limpiamente sin traza de error.",
    ])

    # ── SECCION 2: Problema real ───────────────────────────────────────────────
    pdf.add_page()
    pdf.titulo_seccion("QUE PROBLEMA RESUELVE EN LA VIDA REAL", "2")

    pdf.parrafo(
        "En escenarios de emergencia, comunicacion tactica o preparacionismo, "
        "la informacion digital necesita ser transmitida, verificada o protegida "
        "con herramientas que no dependan de infraestructura externa. "
        "La mayoria de conversores online requieren internet, cuentas o instalan "
        "docenas de dependencias que pueden no estar disponibles en campo."
    )

    casos = [
        ("Radio amateur / HF / VHF",
         "Transmitir coordenadas GPS en formato DMS para comunicacion de emergencia. "
         "Convertir mensajes a codigo Morse para transmision por radio. "
         "Verificar frecuencias expresadas en formato hexadecimal u octal."),
        ("Verificacion de datos de campo",
         "Confirmar checksums, identificadores de equipo, "
         "numeros de serie o claves de acceso expresados en diferentes bases numericas. "
         "Comparar coordenadas recibidas por radio con las del mapa."),
        ("Comunicaciones con ofuscacion basica",
         "Aplicar cifrado Cesar o ROT13 a mensajes antes de transmitirlos "
         "por canales no cifrados. Identificar el desplazamiento correcto "
         "con fuerza bruta cuando se recibe un mensaje de origen desconocido."),
        ("Intercambio de datos entre sistemas",
         "Convertir datos binarios a Base64 para transmision en texto plano "
         "por canales que no soportan datos binarios (correo, SMS, radio digital). "
         "Revertir datos Base64 recibidos al texto original."),
        ("Operacion sin conexion",
         "Toda la herramienta corre localmente en un equipo aislado, "
         "una Raspberry Pi, una laptop de campo o cualquier sistema con Python 3. "
         "No requiere actualizaciones ni licencias."),
    ]

    for titulo, desc in casos:
        pdf.titulo_sub(titulo)
        pdf.parrafo(desc)

    pdf.alerta(
        "El cifrado Cesar y ROT13 son herramientas de ofuscacion basica, NO de seguridad criptografica. "
        "Para comunicaciones sensibles usar cifrado simetrico robusto (AES).",
        tipo="warning"
    )

    # ── SECCION 3: Como usarlo ─────────────────────────────────────────────────
    pdf.add_page()
    pdf.titulo_seccion("COMO USARLO — INSTALACION Y EJECUCION", "3")

    pdf.titulo_sub("Requisitos")
    pdf.viñeta([
        "Python 3.8 o superior (verificar con: python --version)",
        "Sin librerias de terceros para el script principal (convertidor.py)",
        "fpdf2 solo para generar documentacion PDF (pip install fpdf2)",
        "Terminal con soporte ANSI: Windows Terminal, PowerShell, cualquier terminal Linux/macOS",
    ])

    pdf.titulo_sub("Instalacion en Windows")
    pdf.bloque_codigo([
        "# 1. Clonar o descargar el repositorio",
        "git clone <url-del-repositorio>",
        "cd app-convertidor_date",
        "",
        "# 2. Ejecutar directamente (sin instalacion)",
        "python convertidor.py",
        "",
        "# 3. Opcional: generar documentacion PDF",
        "pip install fpdf2",
        "python generar_docs.py",
    ], titulo="CMD / PowerShell / Windows Terminal")

    pdf.titulo_sub("Instalacion en Linux / macOS")
    pdf.bloque_codigo([
        "# 1. Clonar el repositorio",
        "git clone <url-del-repositorio>",
        "cd app-convertidor_date",
        "",
        "# 2. Ejecutar",
        "python3 convertidor.py",
        "",
        "# 3. Opcional: hacer ejecutable directamente",
        "chmod +x convertidor.py",
        "./convertidor.py   # requiere shebang: #!/usr/bin/env python3",
        "",
        "# 4. Opcional: generar documentacion PDF",
        "pip3 install fpdf2",
        "python3 generar_docs.py",
    ], titulo="Bash / Zsh")

    pdf.titulo_sub("Navegacion del menu")
    pdf.parrafo(
        "Al ejecutar el script aparece el menu principal. "
        "Escribe el numero de la opcion y presiona Enter. "
        "Para volver atras selecciona [0]. "
        "Para salir desde el menu principal selecciona [0]. "
        "Para interrumpir en cualquier momento: Ctrl + C."
    )

    pdf.titulo_sub("Ejemplos de uso rapido")
    pdf.tabla(
        ["Tarea", "Ruta de menu"],
        [
            ["Decimal 255 a todas las bases",      "1 > 1 > ingresar 255"],
            ["Texto 'SOS' a Morse",                "2 > 1 > ingresar SOS"],
            ["Coordenadas -34.6037 a DMS",         "3 > 1 > ingresar -34.6037 > lat"],
            ["Cifrar 'HOLA' con desplaz. 3",       "4 > 1 > ingresar HOLA > 3"],
            ["'ALPHA BRAVO' = AB en NATO",         "5 > 1 > ingresar AB"],
        ],
        col_widths=[70, 100]
    )

    pdf.titulo_sub("Sololucion de problemas comunes")
    problemas = [
        ("No se ven colores (CMD clasico)",
         "Usar Windows Terminal o PowerShell. En CMD ejecutar 'color' antes del script."),
        ("'python' no reconocido",
         "Verificar PATH de Python. En Linux usar 'python3'. "
         "Instalar desde python.org si es necesario."),
        ("Caracteres especiales corruptos",
         "Asegurar que la terminal usa codificacion UTF-8. "
         "En Windows Terminal esto es el comportamiento predeterminado."),
        ("'pip' no reconocido",
         "Usar 'python -m pip install fpdf2' en su lugar."),
    ]
    for prob, sol in problemas:
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.set_text_color(*C_GRIS_O)
        pdf.set_x(MARGEN + 2)
        pdf.cell(0, 6, prob, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(*C_GRIS_M)
        pdf.set_x(MARGEN + 8)
        pdf.multi_cell(0, 5, sol)
        pdf.ln(1)

    # ── SECCION 4: Por que esta construido asi ─────────────────────────────────
    pdf.add_page()
    pdf.titulo_seccion("POR QUE ESTA CONSTRUIDO ASI", "4")

    decisiones = [
        (
            "Sin dependencias externas en el script principal",
            "En escenarios de campo o emergencia, instalar paquetes puede no ser posible. "
            "Python 3 en una instalacion minima incluye os, sys y base64 que son todo "
            "lo necesario. Basta con copiar un solo archivo .py a cualquier medio.",
        ),
        (
            "Arquitectura de archivo unico",
            "Toda la logica vive en convertidor.py. Facil de copiar a un USB, "
            "enviar por radio digital (packet radio), incluir en una imagen minima "
            "de sistema o leer completo en minutos. No hay modulos que rastrear.",
        ),
        (
            "Separacion de logica y UI (funciones puras)",
            "Cada conversion (dec_a_bin, texto_a_morse, dd_a_dms, etc.) es una "
            "funcion pura sin efectos secundarios ni acceso a input/print. "
            "Esto permite importarlas en otros scripts, testearlas en aislamiento "
            "o integrarlas en un futuro CLI o API sin tocar la UI.",
        ),
        (
            "ANSI nativo sin librerias de color",
            "Los colores y el diseno de caja usan secuencias ANSI directas. "
            "No se usa rich, colorama ni curses. Todos los terminales modernos "
            "(Windows Terminal, PowerShell 7+, todos los terminales Linux/macOS) "
            "soportan ANSI sin configuracion adicional.",
        ),
        (
            "Validacion solo en bordes del sistema",
            "Las unicas validaciones ocurren donde el usuario introduce datos: "
            "conversion de tipo, rangos GPS, direcciones DMS. El codigo interno "
            "confia en sus propias invariantes. Esto evita defensas redundantes "
            "que aumentan complejidad sin aportar valor.",
        ),
        (
            "Errores descriptivos con contexto",
            "Cuando una validacion falla, el ValueError incluye el motivo especifico "
            "(ej: 'Fuera de rango para latitud (max +/-90)') y se propaga con str(e) "
            "al usuario. No se oculta el motivo detras de mensajes genericos.",
        ),
    ]

    for titulo, desc in decisiones:
        pdf.titulo_sub(titulo)
        pdf.parrafo(desc)

    pdf.titulo_sub("Estructura del codigo")
    pdf.bloque_codigo([
        "convertidor.py",
        "  Paleta ANSI (constantes de color)",
        "  Datos globales (MORSE, NATO --- dicts inmutables)",
        "  UI helpers  (linea, caja_*, header, mostrar_resultado, error, pausa)",
        "  Conversiones puras",
        "    dec_a_bin / todas_las_bases",
        "    texto_a_morse / morse_a_texto",
        "    texto_a_binario / binario_a_texto",
        "    dd_a_dms / dms_a_dd",
        "    cesar / rot13",
        "  Menus  (menu_numerico, menu_texto_codigo, menu_gps, menu_cifrado, menu_nato)",
        "    menu_principal  <-- entry point",
    ])

    # ── SECCION 5: Roadmap ─────────────────────────────────────────────────────
    pdf.add_page()
    pdf.titulo_seccion("QUE HACER DESPUES — ROADMAP", "5")

    pdf.parrafo(
        "Ideas ordenadas por impacto para el caso de uso preparacionista. "
        "Las primeras son extensiones directas del script actual; "
        "las ultimas representan evoluciones mas profundas del proyecto."
    )

    roadmap = [
        ("ALTA",   "Exportar resultados a .txt",
         "Guardar conversiones en archivo para consulta offline posterior. "
         "Una linea de codigo: open('resultados.txt', 'a').write(...)"),
        ("ALTA",   "Modo CLI (argumentos de linea de comandos)",
         "python convertidor.py --morse 'SOS' para scripting y automatizacion. "
         "Usar argparse de stdlib, sin dependencias."),
        ("ALTA",   "Generador de claves OTP",
         "One-Time Pad con os.urandom() para cifrado teoricamente indestructible. "
         "Util para comunicaciones de alto secreto en campo."),
        ("MEDIA",  "Frecuencias de radio",
         "Hz <-> kHz <-> MHz, calculo de longitud de onda, dimensiones de antena. "
         "Directamente util para radioaficionados preparacionistas."),
        ("MEDIA",  "Codigos Q y abreviaturas",
         "Tabla de referencia QTH, QRM, QSO, etc. para radioaficion. "
         "Consulta rapida en campo sin conexion."),
        ("MEDIA",  "Historial de sesion",
         "Guardar las ultimas N conversiones en memoria durante la sesion. "
         "Opcion para ver o rehacer conversiones previas."),
        ("BAJA",   "Empaquetado como ejecutable",
         "pyinstaller --onefile convertidor.py genera un .exe/.bin sin Python. "
         "Distribuible en cualquier sistema sin instalar nada."),
        ("BAJA",   "Puerto a Bash puro",
         "Para routers OpenWRT, sistemas embebidos o entornos sin Python. "
         "Conversiones basicas en shell script."),
    ]

    pdf.tabla(
        ["Prioridad", "Funcion", "Descripcion"],
        [[p, f, d] for p, f, d in roadmap],
        col_widths=[18, 40, 114]
    )

    # ── APENDICE: Referencia rapida ────────────────────────────────────────────
    pdf.add_page()
    pdf.titulo_seccion("REFERENCIA RAPIDA DE MODULOS", "A")

    pdf.titulo_sub("Morse — formato de entrada/salida")
    pdf.parrafo(
        "Letras separadas por un espacio. Palabras separadas por ' / ' (espacio-barra-espacio). "
        "Ejemplo: '... --- ...' = SOS  |  '.... --- .-.. .- / -- ..- -. -.. ---' = HOLA MUNDO"
    )

    pdf.titulo_sub("Binario de texto — formato")
    pdf.parrafo(
        "Cada caracter se convierte a su valor binario separado por espacio. "
        "Ejemplo: 'Hi' -> '1001000 1101001'. "
        "Nota: caracteres no-ASCII (tildes, emojis) generan grupos de mas de 8 bits."
    )

    pdf.titulo_sub("GPS — rangos validos")
    pdf.tabla(
        ["Campo", "Rango valido", "Ejemplo"],
        [
            ["Latitud DD",   "-90.0 a +90.0",     "-34.603722"],
            ["Longitud DD",  "-180.0 a +180.0",   "-58.381592"],
            ["Grados DMS",   "0 a 90 (lat) / 180 (lon)", "34"],
            ["Minutos DMS",  "0 a 59",            "36"],
            ["Segundos DMS", "0.0 a 59.999...",   "13.3992"],
            ["Direccion",    "N, S, E, O (o W)",  "S"],
        ],
        col_widths=[45, 50, 77]
    )

    pdf.titulo_sub("Cifrado Cesar — notas")
    pdf.viñeta([
        "Solo afecta letras A-Z y a-z. Numeros, espacios y simbolos pasan sin cambio.",
        "Desplazamiento > 26 funciona correctamente (se aplica modulo 26).",
        "ROT13 es Cesar con desplazamiento 13. Aplicarlo dos veces devuelve el original.",
        "Fuerza bruta muestra los 25 posibles descifrados. El correcto es legible.",
    ])

    pdf.titulo_sub("Glosario")
    pdf.tabla(
        ["Termino", "Descripcion"],
        [
            ["DD",      "Decimal Degrees — coordenadas GPS como numero decimal"],
            ["DMS",     "Degrees Minutes Seconds — formato clasico de cartografia"],
            ["OTP",     "One-Time Pad — cifrado de clave de un solo uso"],
            ["Base64",  "Codificacion de bytes a texto ASCII de 64 caracteres"],
            ["ROT13",   "Rotacion de 13 posiciones en el alfabeto, variante de Cesar"],
            ["NATO",    "Alfabeto fonetico estandar de la OTAN para comunicacion verbal"],
            ["Morse",   "Codigo de puntos y rayas para transmision por radio o luz"],
            ["HF",      "High Frequency — banda de radio de 3 a 30 MHz"],
        ],
        col_widths=[22, 150]
    )

    # ── Guardar ────────────────────────────────────────────────────────────────
    pdf.output(SALIDA)
    print(f"PDF generado: {SALIDA}")
    print(f"Paginas: {pdf.page}")


if __name__ == "__main__":
    try:
        generar()
    except ImportError:
        print("ERROR: Instala fpdf2 primero:")
        print("  pip install fpdf2")
        sys.exit(1)
    except Exception as e:
        print(f"ERROR al generar PDF: {e}")
        raise
