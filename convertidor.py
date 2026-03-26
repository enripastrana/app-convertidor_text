"""
CONVERTIDOR TÁCTICO — Herramienta de comunicación y codificación para preparacionistas.
Sin dependencias externas. Solo librería estándar de Python 3.
"""

import os
import sys
import base64

# ─── Habilitar ANSI en Windows ───────────────────────────────────────────────
if sys.platform == "win32":
    os.system("color")

# ─── Paleta de colores ────────────────────────────────────────────────────────
R = "\033[0m"           # Reset
BOLD = "\033[1m"
DIM = "\033[2m"

# Colores tácticos
VERDE = "\033[92m"
VERDE_DIM = "\033[32m"
AMARILLO = "\033[93m"
ROJO = "\033[91m"
CYAN = "\033[96m"
BLANCO = "\033[97m"
GRIS = "\033[90m"

# Combinaciones
TITULO = f"{BOLD}{VERDE}"
MENU_NUM = f"{BOLD}{AMARILLO}"
MENU_TEXT = f"{VERDE}"
INPUT_PROMPT = f"{BOLD}{CYAN}"
ERROR_COLOR = f"{BOLD}{ROJO}"
SEPARADOR = f"{VERDE_DIM}"
ETIQUETA = f"{GRIS}"
VALOR = f"{BOLD}{VERDE}"

# ─── Morse ────────────────────────────────────────────────────────────────────
MORSE = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',
    'E': '.',     'F': '..-.',  'G': '--.',   'H': '....',
    'I': '..',    'J': '.---',  'K': '-.-',   'L': '.-..',
    'M': '--',    'N': '-.',    'O': '---',   'P': '.--.',
    'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',
    'Y': '-.--',  'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..',  '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', '!': '-.-.--',
    '/': '-..-.',  '(': '-.--.',  ')': '-.--.-', '&': '.-...',
    ':': '---...', ';': '-.-.-.', '=': '-...-',  '+': '.-.-.',
    '-': '-....-', '_': '..--.-', '"': '.-..-.', '@': '.--.-.',
    "'": '.----.',
}
MORSE_INV = {v: k for k, v in MORSE.items()}

# ─── NATO ─────────────────────────────────────────────────────────────────────
NATO = {
    'A': 'Alpha',   'B': 'Bravo',    'C': 'Charlie', 'D': 'Delta',
    'E': 'Echo',    'F': 'Foxtrot',  'G': 'Golf',    'H': 'Hotel',
    'I': 'India',   'J': 'Juliet',   'K': 'Kilo',    'L': 'Lima',
    'M': 'Mike',    'N': 'November', 'O': 'Oscar',   'P': 'Papa',
    'Q': 'Quebec',  'R': 'Romeo',    'S': 'Sierra',  'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor',   'W': 'Whiskey', 'X': 'X-ray',
    'Y': 'Yankee',  'Z': 'Zulu',
    '0': 'Zero',    '1': 'One',      '2': 'Two',     '3': 'Three',
    '4': 'Four',    '5': 'Five',     '6': 'Six',     '7': 'Seven',
    '8': 'Eight',   '9': 'Niner',
}

# ─── Helpers de UI ───────────────────────────────────────────────────────────
ANCHO = 62

def limpiar():
    os.system("cls" if sys.platform == "win32" else "clear")

def linea(char="─", color=SEPARADOR):
    print(f"{color}{char * ANCHO}{R}")

def caja_top(color=SEPARADOR):
    print(f"{color}╔{'═' * (ANCHO - 2)}╗{R}")

def caja_bot(color=SEPARADOR):
    print(f"{color}╚{'═' * (ANCHO - 2)}╝{R}")

def caja_mid(texto="", color_borde=SEPARADOR, color_texto=MENU_TEXT, centrar=False):
    if centrar:
        contenido = texto.center(ANCHO - 4)
    else:
        contenido = texto.ljust(ANCHO - 4)
    print(f"{color_borde}║ {color_texto}{contenido}{color_borde} ║{R}")

def header():
    limpiar()
    caja_top()
    caja_mid()
    caja_mid("  ▓▓▓  ▓▓▓  ▓  ▓  ▓   ▓  ▓▓▓  ▓▓▓  ▓▓▓  ▓▓▓  ▓▓▓  ▓▓▓  ",
             color_texto=VERDE_DIM, centrar=False)
    caja_mid("  ▒ ▒  ▒ ▒  ▒▒ ▒  ▒   ▒  ▒    ▒ ▒  ▒    ▒    ▒ ▒  ▒ ▒  ",
             color_texto=DIM + VERDE_DIM, centrar=False)
    caja_mid("  CONVERTIDOR  TÁCTICO  ·  PREPARACIONISMO  DIGITAL      ",
             color_texto=TITULO, centrar=False)
    caja_mid("  Binario · Hex · Octal · Morse · Base64 · GPS · Cifrado ",
             color_texto=GRIS, centrar=False)
    caja_mid()
    caja_bot()
    print()

def titulo_seccion(texto):
    # FIX: calcular pad_izq y pad_der por separado para evitar off-by-one
    # cuando (ANCHO - 4 - len(texto)) es impar.
    espacio_total = ANCHO - 4 - len(texto)
    pad_izq = espacio_total // 2
    pad_der = espacio_total - pad_izq
    print()
    print(f"{SEPARADOR}┌{'─' * (ANCHO - 2)}┐{R}")
    print(f"{SEPARADOR}│{R}{' ' * pad_izq}{TITULO} {texto} {R}{' ' * pad_der}{SEPARADOR}│{R}")
    print(f"{SEPARADOR}└{'─' * (ANCHO - 2)}┘{R}")

def mostrar_resultado(pares):
    """
    Muestra pares (etiqueta, valor) con wrapping automático para valores largos.
    FIX: valores que superan el ancho disponible ahora se parten en líneas.
    """
    MAX_VAL = ANCHO - 24  # 2 indent + 20 etiqueta + 2 margen
    print()
    linea("·")
    for etiqueta, valor in pares:
        if len(valor) <= MAX_VAL:
            print(f"  {ETIQUETA}{etiqueta:<20}{R}{VALOR}{valor}{R}")
        else:
            print(f"  {ETIQUETA}{etiqueta:<20}{R}{VALOR}{valor[:MAX_VAL]}{R}")
            for i in range(MAX_VAL, len(valor), MAX_VAL):
                print(f"  {'':20}{VALOR}{valor[i:i + MAX_VAL]}{R}")
    linea("·")

def pedir_input(prompt):
    print()
    return input(f"  {INPUT_PROMPT}▶ {prompt}: {R}").strip()

def pausa():
    print()
    input(f"  {GRIS}[ Presiona Enter para continuar... ]{R}")

def error(msg):
    # FIX: eliminado pausa() interno. Cada menú gestiona su propia pausa()
    # para evitar el doble "presiona Enter" que ocurría en todos los flujos de error.
    print(f"\n  {ERROR_COLOR}✗ ERROR: {msg}{R}")

def opcion_menu(num, texto, atajo=""):
    at = f"  {GRIS}{atajo}{R}" if atajo else ""
    print(f"  {MENU_NUM}[{num}]{R}  {MENU_TEXT}{texto}{R}{at}")

# ─── Conversiones numéricas ──────────────────────────────────────────────────

def dec_a_bin(n):
    if n == 0:
        return "0"
    negativo = n < 0
    n = abs(n)
    bits = ""
    while n:
        bits = str(n % 2) + bits
        n //= 2
    return ("-" if negativo else "") + bits

def todas_las_bases(n):
    return [
        ("Decimal (Base 10)", str(n)),
        ("Binario  (Base  2)", dec_a_bin(n)),
        ("Octal    (Base  8)", oct(abs(n)).replace("0o", "") if n >= 0 else "-" + oct(abs(n)).replace("0o", "")),
        ("Hex      (Base 16)", hex(n).replace("0x", "").upper() if n >= 0 else "-" + hex(abs(n)).replace("0x", "").upper()),
    ]

def menu_numerico():
    while True:
        header()
        titulo_seccion("CONVERSIONES NUMÉRICAS")
        print()
        opcion_menu(1, "Decimal  →  Todas las bases")
        opcion_menu(2, "Binario  →  Decimal / Hex / Octal")
        opcion_menu(3, "Hexadecimal  →  Decimal / Bin / Octal")
        opcion_menu(4, "Octal  →  Decimal / Bin / Hex")
        print()
        opcion_menu(0, "Volver al menú principal")
        print()

        op = pedir_input("Selecciona")

        if op == "0":
            break
        elif op == "1":
            try:
                n = int(pedir_input("Número decimal"))
                mostrar_resultado(todas_las_bases(n))
            except ValueError:
                error("Ingresa un número entero válido.")
        elif op == "2":
            try:
                val = pedir_input("Número en binario (ej: 1101)")
                n = int(val, 2)
                mostrar_resultado(todas_las_bases(n))
            except ValueError:
                error("Binario inválido. Solo usa 0 y 1.")
        elif op == "3":
            try:
                val = pedir_input("Número en hexadecimal (ej: 1A3F)")
                n = int(val, 16)
                mostrar_resultado(todas_las_bases(n))
            except ValueError:
                error("Hexadecimal inválido. Usa 0-9 y A-F.")
        elif op == "4":
            try:
                val = pedir_input("Número en octal (ej: 755)")
                n = int(val, 8)
                mostrar_resultado(todas_las_bases(n))
            except ValueError:
                error("Octal inválido. Solo usa dígitos 0-7.")
        else:
            error("Opción no válida.")
        pausa()

# ─── Texto / Código ──────────────────────────────────────────────────────────

def texto_a_morse(texto):
    resultado = []
    for char in texto.upper():
        if char == " ":
            resultado.append("/")
        elif char in MORSE:
            resultado.append(MORSE[char])
        else:
            resultado.append(f"[{char}?]")
    return " ".join(resultado)

def morse_a_texto(morse):
    palabras = morse.strip().split(" / ")
    resultado = []
    for palabra in palabras:
        letras = []
        for codigo in palabra.split():
            if codigo in MORSE_INV:
                letras.append(MORSE_INV[codigo])
            else:
                letras.append(f"[{codigo}?]")
        resultado.append("".join(letras))
    return " ".join(resultado)

def texto_a_binario(texto):
    # FIX: advertir si hay caracteres no-ASCII cuyo ord() supera 8 bits.
    # Por ejemplo ord('€') = 8364 → 13 bits → el resultado no es reversible
    # de forma estándar con grupos de 8 bits.
    no_ascii = [c for c in texto if ord(c) > 127]
    advertencia = None
    if no_ascii:
        unicos = "".join(dict.fromkeys(no_ascii))
        advertencia = f"Advertencia: '{unicos}' supera ASCII — bits variables"
    resultado = " ".join(f"{ord(c):b}" for c in texto)
    return resultado, advertencia

def binario_a_texto(bin_str):
    grupos = bin_str.strip().split()
    chars = []
    for g in grupos:
        try:
            chars.append(chr(int(g, 2)))
        except ValueError:
            chars.append(f"[{g}?]")
    return "".join(chars)

def menu_texto_codigo():
    while True:
        header()
        titulo_seccion("TEXTO ↔ CÓDIGO")
        print()
        opcion_menu(1, "Texto      →  Código Morse")
        opcion_menu(2, "Morse      →  Texto")
        opcion_menu(3, "Texto      →  Binario (por carácter)")
        opcion_menu(4, "Binario    →  Texto")
        opcion_menu(5, "Texto      →  Base64")
        opcion_menu(6, "Base64     →  Texto")
        opcion_menu(7, "Texto      →  Tabla ASCII")
        print()
        opcion_menu(0, "Volver al menú principal")
        print()

        op = pedir_input("Selecciona")

        if op == "0":
            break
        elif op == "1":
            txt = pedir_input("Texto")
            morse = texto_a_morse(txt)
            mostrar_resultado([
                ("Original", txt),
                ("Morse", morse),
                ("", ""),
                ("· = punto   − = raya", "/ = separador de palabras"),
            ])
        elif op == "2":
            morse = pedir_input("Código Morse (separa letras con espacio, palabras con /)")
            txt = morse_a_texto(morse)
            mostrar_resultado([("Morse", morse), ("Texto", txt)])
        elif op == "3":
            txt = pedir_input("Texto")
            binario, advertencia = texto_a_binario(txt)
            pares = [("Original", txt), ("Binario", binario)]
            if advertencia:
                pares.append(("⚠", advertencia))
            mostrar_resultado(pares)
        elif op == "4":
            binario = pedir_input("Binario (grupos de bits separados por espacio)")
            txt = binario_a_texto(binario)
            mostrar_resultado([("Binario", binario), ("Texto", txt)])
        elif op == "5":
            txt = pedir_input("Texto")
            b64 = base64.b64encode(txt.encode("utf-8")).decode("ascii")
            mostrar_resultado([("Original", txt), ("Base64", b64)])
        elif op == "6":
            b64 = pedir_input("Cadena Base64")
            # FIX: capturar excepciones específicas en lugar de Exception genérico.
            # UnicodeDecodeError ocurre si los bytes decodificados no son UTF-8 válido.
            try:
                txt = base64.b64decode(b64.encode("ascii")).decode("utf-8")
                mostrar_resultado([("Base64", b64), ("Texto", txt)])
            except (ValueError, UnicodeDecodeError) as e:
                error(f"Base64 inválido: {e}")
            except Exception as e:
                error(f"Error inesperado: {e}")
        elif op == "7":
            txt = pedir_input("Texto")
            print()
            linea("·")
            print(f"  {ETIQUETA}{'Char':<6}{'Dec':>5}{'Hex':>6}{'Oct':>6}{'Bin':>10}{R}")
            linea()
            for c in txt:
                n = ord(c)
                print(f"  {VALOR}{c!r:<6}{R}"
                      f"{VERDE}{n:>5}{R}"
                      f"{CYAN}{hex(n):>6}{R}"
                      f"{AMARILLO}{oct(n):>6}{R}"
                      f"{GRIS}{bin(n):>10}{R}")
            linea("·")
        else:
            error("Opción no válida.")
        pausa()

# ─── Coordenadas GPS ─────────────────────────────────────────────────────────

def dd_a_dms(grados_dec, tipo="lat"):
    # FIX: validar rango antes de calcular.
    limite = 90.0 if tipo == "lat" else 180.0
    if abs(grados_dec) > limite:
        raise ValueError(f"Fuera de rango para {'latitud' if tipo == 'lat' else 'longitud'} (máx ±{limite:.0f}°)")

    negativo = grados_dec < 0
    grados_dec = abs(grados_dec)
    grados = int(grados_dec)
    minutos_dec = (grados_dec - grados) * 60
    minutos = int(minutos_dec)
    segundos = (minutos_dec - minutos) * 60

    if tipo == "lat":
        direccion = "S" if negativo else "N"
    else:
        direccion = "O" if negativo else "E"

    return f"{grados}° {minutos}' {segundos:.4f}\" {direccion}"

def dms_a_dd(grados, minutos, segundos, direccion):
    # FIX: validar rangos y dirección para evitar resultados silenciosamente incorrectos.
    direcciones_validas = ("N", "S", "E", "O", "W")
    if direccion.upper() not in direcciones_validas:
        raise ValueError(f"Dirección '{direccion}' inválida. Usa: N, S, E, O, W")
    if grados < 0:
        raise ValueError("Grados deben ser positivos; usa la dirección para el signo")
    if not (0 <= minutos < 60):
        raise ValueError("Minutos deben estar en el rango [0, 59]")
    if not (0 <= segundos < 60):
        raise ValueError("Segundos deben estar en el rango [0, 60)")

    dd = grados + minutos / 60 + segundos / 3600
    if direccion.upper() in ("S", "O", "W"):
        dd = -dd
    return dd

def menu_gps():
    while True:
        header()
        titulo_seccion("COORDENADAS GPS")
        print()
        opcion_menu(1, "Decimal (DD)  →  Grados° Min' Seg\" (DMS)")
        opcion_menu(2, "DMS           →  Decimal (DD)")
        opcion_menu(3, "Convertir punto completo (lat + lon)")
        print()
        opcion_menu(0, "Volver al menú principal")
        print()
        print(f"  {GRIS}  Formato DD:  -34.603722  /  Formato DMS:  34° 36' 13.3992\" S{R}")
        print()

        op = pedir_input("Selecciona")

        if op == "0":
            break
        elif op == "1":
            # FIX: propagar el mensaje de ValueError de dd_a_dms al usuario.
            try:
                val = float(pedir_input("Coordenada decimal (negativo = S u O)"))
                t = pedir_input("¿Es latitud o longitud? [lat/lon]").lower()
                tipo = "lat" if t.startswith("la") else "lon"
                dms = dd_a_dms(val, tipo)
                mostrar_resultado([("Decimal (DD)", f"{val}"), ("DMS", dms)])
            except ValueError as e:
                error(str(e))
        elif op == "2":
            try:
                g = float(pedir_input("Grados"))
                m = float(pedir_input("Minutos"))
                s = float(pedir_input("Segundos"))
                d = pedir_input("Dirección [N/S/E/O/W]").strip()
                dd = dms_a_dd(g, m, s, d)
                mostrar_resultado([
                    ("DMS", f"{int(g)}° {int(m)}' {s}\" {d.upper()}"),
                    ("Decimal (DD)", f"{dd:.8f}"),
                ])
            except ValueError as e:
                error(str(e))
        elif op == "3":
            try:
                lat = float(pedir_input("Latitud decimal"))
                lon = float(pedir_input("Longitud decimal"))
                mostrar_resultado([
                    ("Latitud  DD", f"{lat}"),
                    ("Latitud  DMS", dd_a_dms(lat, "lat")),
                    ("Longitud DD", f"{lon}"),
                    ("Longitud DMS", dd_a_dms(lon, "lon")),
                    ("Google Maps", f"{lat},{lon}"),
                ])
            except ValueError as e:
                error(str(e))
        else:
            error("Opción no válida.")
        pausa()

# ─── Cifrado básico ──────────────────────────────────────────────────────────

def cesar(texto, desplazamiento, descifrar=False):
    if descifrar:
        desplazamiento = -desplazamiento
    resultado = []
    for c in texto:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            resultado.append(chr((ord(c) - base + desplazamiento) % 26 + base))
        else:
            resultado.append(c)
    return "".join(resultado)

def rot13(texto):
    return cesar(texto, 13)

def menu_cifrado():
    while True:
        header()
        titulo_seccion("CIFRADO BÁSICO")
        print()
        opcion_menu(1, "Cifrado César  →  Cifrar")
        opcion_menu(2, "Cifrado César  →  Descifrar")
        opcion_menu(3, "ROT13 (cifrar / descifrar)")
        opcion_menu(4, "Fuerza bruta César (probar todos los desplazamientos)")
        print()
        opcion_menu(0, "Volver al menú principal")
        print()
        print(f"  {GRIS}  ⚠  Solo para uso táctico básico. No usar para seguridad real.{R}")
        print()

        op = pedir_input("Selecciona")

        if op == "0":
            break
        elif op in ("1", "2"):
            descifrar = op == "2"
            txt = pedir_input("Texto")
            try:
                desp = int(pedir_input("Desplazamiento (1-25)"))
                resultado = cesar(txt, desp, descifrar)
                accion = "Descifrado" if descifrar else "Cifrado"
                # FIX: eliminado f-string sin interpolación en la etiqueta.
                mostrar_resultado([
                    ("Original", txt),
                    ("Desplazamiento", str(desp)),
                    (accion, resultado),
                ])
            except ValueError:
                error("Desplazamiento inválido.")
        elif op == "3":
            txt = pedir_input("Texto")
            resultado = rot13(txt)
            mostrar_resultado([("Original", txt), ("ROT13", resultado)])
        elif op == "4":
            txt = pedir_input("Texto cifrado")
            print()
            linea("·")
            print(f"  {ETIQUETA}{'Desp':>5}  {'Resultado'}{R}")
            linea()
            for i in range(1, 26):
                print(f"  {MENU_NUM}[{i:>2}]{R}   {MENU_TEXT}{cesar(txt, i, descifrar=True)}{R}")
            linea("·")
        else:
            error("Opción no válida.")
        pausa()

# ─── Alfabeto Fonético NATO ──────────────────────────────────────────────────

def menu_nato():
    while True:
        header()
        titulo_seccion("ALFABETO FONÉTICO NATO")
        print()
        opcion_menu(1, "Texto  →  Fonético NATO")
        opcion_menu(2, "Ver tabla completa")
        print()
        opcion_menu(0, "Volver al menú principal")
        print()

        op = pedir_input("Selecciona")

        if op == "0":
            break
        elif op == "1":
            txt = pedir_input("Texto")
            palabras_foneticas = []
            for c in txt.upper():
                if c in NATO:
                    palabras_foneticas.append(NATO[c])
                elif c == " ":
                    palabras_foneticas.append("·")
                else:
                    palabras_foneticas.append(f"[{c}]")
            print()
            linea("·")
            print(f"  {ETIQUETA}Original: {VALOR}{txt}{R}")
            print()
            print(f"  {ETIQUETA}Fonético:{R}")
            # FIX: renombrado a fonetico_str para evitar shadowing de la función linea().
            # Antes: `linea = "  " + ...` hacía que linea() fallara en la siguiente iteración.
            fonetico_str = "  " + " - ".join(f"{CYAN}{w}{R}" for w in palabras_foneticas)
            print(fonetico_str)
            print()
            linea("·")
        elif op == "2":
            print()
            linea("·")
            col = 0
            row = []
            for letra, palabra in NATO.items():
                row.append(f"  {MENU_NUM}{letra}{R} {MENU_TEXT}{palabra:<10}{R}")
                col += 1
                if col == 3:
                    print("".join(row))
                    row = []
                    col = 0
            if row:
                print("".join(row))
            linea("·")
        else:
            error("Opción no válida.")
        pausa()

# ─── Menú principal ──────────────────────────────────────────────────────────

def menu_principal():
    while True:
        header()

        print(f"  {TITULO}MENÚ PRINCIPAL{R}")
        print()
        opcion_menu(1, "Conversiones Numéricas",    "  Dec · Bin · Hex · Oct")
        opcion_menu(2, "Texto ↔ Código",             "  Morse · Binario · Base64 · ASCII")
        opcion_menu(3, "Coordenadas GPS",            "  DD ↔ DMS")
        opcion_menu(4, "Cifrado Básico",             "  César · ROT13")
        opcion_menu(5, "Alfabeto Fonético NATO",     "  Alpha, Bravo...")
        print()
        opcion_menu(0, "Salir")
        print()
        linea()
        print(f"  {GRIS}Todas las conversiones son locales. Sin conexión a internet.{R}")
        print()

        op = pedir_input("Selecciona módulo")

        if op == "0":
            limpiar()
            print(f"\n  {VERDE}Hasta pronto. Mantente preparado.{R}\n")
            sys.exit(0)
        elif op == "1":
            menu_numerico()
        elif op == "2":
            menu_texto_codigo()
        elif op == "3":
            menu_gps()
        elif op == "4":
            menu_cifrado()
        elif op == "5":
            menu_nato()
        else:
            error("Opción no válida. Elige entre 0 y 5.")
            pausa()

# ─── Entry point ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print(f"\n\n  {GRIS}Interrupción detectada. Saliendo...{R}\n")
        sys.exit(0)
