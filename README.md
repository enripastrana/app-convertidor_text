# CONVERTIDOR TÁCTICO

**Herramienta de codificación y comunicación para preparacionistas**

> Funciona 100 % offline · Sin dependencias externas · Solo Python 3 estándar

---

## ¿Qué hace?

Terminal interactivo con menú estilizado que convierte y codifica datos digitales en múltiples formatos. Diseñado para operar sin internet, sin cuentas, sin servicios externos.

| Módulo | Operaciones |
|--------|-------------|
| **Conversiones Numéricas** | Decimal ↔ Binario · Hexadecimal · Octal (todas las bases simultáneamente) |
| **Texto ↔ Código** | Morse · Binario por carácter · Base64 · Tabla ASCII con Dec/Hex/Oct/Bin |
| **Coordenadas GPS** | Decimal (DD) ↔ Grados° Min′ Seg″ (DMS) · Conversión de punto completo lat+lon |
| **Cifrado Básico** | César (cifrar/descifrar) · ROT13 · Fuerza bruta (25 desplazamientos) |
| **Alfabeto Fonético NATO** | Texto → Alpha · Bravo · Charlie... · Tabla de referencia completa |

---

## ¿Qué problema resuelve?

En escenarios de emergencia o comunicación táctica, la información digital necesita ser transmitida, verificada o protegida con herramientas que **no dependan de servicios en la nube ni de conexión a internet**.

Casos de uso reales:

- **Radio amateur / HF**: Transmitir coordenadas GPS en formato DMS o convertir mensajes a Morse para comunicaciones de emergencia.
- **Verificación de datos**: Confirmar checksums, identificadores de equipo o frecuencias expresadas en hexadecimal u octal.
- **Comunicaciones seguras básicas**: Ofuscar mensajes con César o ROT13 antes de transmitirlos por canales no cifrados.
- **Interoperabilidad**: Convertir datos entre formatos binario/Base64 para almacenamiento o transmisión en texto plano.
- **Trabajo sin conexión**: Toda la herramienta corre localmente — funciona en un equipo aislado, una Raspberry Pi o una laptop de campo.

---

## Instalación y ejecución

### Requisitos

- Python 3.8 o superior
- Sin librerías de terceros para el script principal

### Windows

```bat
:: Clonar el repositorio
git clone <url-del-repositorio>
cd app-convertidor_date

:: Ejecutar directamente
python convertidor.py
```

Si tu terminal no muestra colores ANSI (CMD antiguo), usa Windows Terminal o PowerShell:

```powershell
# Windows Terminal / PowerShell
python convertidor.py
```

### Linux / macOS

```bash
# Clonar el repositorio
git clone <url-del-repositorio>
cd app-convertidor_date

# Dar permisos de ejecución (opcional)
chmod +x convertidor.py

# Ejecutar
python3 convertidor.py
# o directamente si tiene shebang
./convertidor.py
```

### Generar documentación PDF (opcional)

```bash
# Requiere fpdf2
pip install fpdf2        # Windows
pip3 install fpdf2       # Linux / macOS

python generar_docs.py   # genera documentacion.pdf
```

---

## ¿Por qué está construido así?

### Decisión 1 — Sin dependencias externas (app principal)
El script `convertidor.py` usa solo la librería estándar de Python (`os`, `sys`, `base64`). En un escenario de campo, instalar paquetes puede no ser posible. Basta con tener Python 3 instalado.

### Decisión 2 — Un solo archivo
Toda la lógica en `convertidor.py`. Fácil de copiar a un USB, enviar por radio digital (packet radio), o incluir en una imagen mínima de sistema.

### Decisión 3 — Separación de lógica y UI
Cada función de conversión (`dec_a_bin`, `texto_a_morse`, `dd_a_dms`, etc.) es pura: sin efectos secundarios, sin acceso a `input()`/`print()`. Esto permite reutilizarlas, testearlas o importarlas en otros scripts sin arrastrar la UI.

### Decisión 4 — ANSI nativo sin librerías de color
Los colores y el diseño de caja se implementan con secuencias ANSI directas. No se usa `rich`, `colorama` ni `curses` para mantener la portabilidad y la ausencia de dependencias.

### Decisión 5 — Validación explícita en bordes del sistema
Las únicas validaciones son en los puntos de entrada del usuario (conversiones de tipo, rangos GPS, dirección DMS). El código interno confía en sus propias invariantes y no añade defensas redundantes.

---

## Arquitectura del código

```
convertidor.py
├── Paleta ANSI (constantes de color)
├── Datos (MORSE, NATO — dicts inmutables en módulo)
├── UI helpers (linea, caja_*, header, mostrar_resultado, pedir_input, pausa, error)
├── Conversiones puras
│   ├── dec_a_bin / todas_las_bases
│   ├── texto_a_morse / morse_a_texto
│   ├── texto_a_binario / binario_a_texto
│   ├── dd_a_dms / dms_a_dd
│   └── cesar / rot13
└── Menús (menu_numerico, menu_texto_codigo, menu_gps, menu_cifrado, menu_nato)
    └── menu_principal  ← entry point
```

---

## Qué hacer después

Ideas ordenadas por impacto para el caso de uso preparacionista:

1. **Exportar resultados a archivo `.txt`** — Guardar conversiones para consulta offline posterior.
2. **Modo no interactivo (CLI args)** — `python convertidor.py --morse "SOS"` para scripting y automatización.
3. **Generador de claves OTP** — One-Time Pad con entropía del sistema (`os.urandom`) para cifrado indestructible.
4. **Conversión de frecuencias de radio** — Hz ↔ kHz ↔ MHz, longitud de onda, cálculo de antenas.
5. **Código Q y abreviaturas de radioafición** — Tabla de referencia QTH, QRM, QSO, etc.
6. **Empaquetado como ejecutable** — `pyinstaller --onefile convertidor.py` para distribuir sin Python instalado.
7. **Puerto a Bash puro** — Para sistemas sin Python (routers OpenWRT, sistemas embebidos mínimos).

---

## Archivos del proyecto

```
app-convertidor_date/
├── convertidor.py       # Script principal — herramienta completa
├── generar_docs.py      # Genera documentacion.pdf (requiere fpdf2)
├── documentacion.pdf    # Documentación completa del proyecto
├── Binario.py           # Script original — conversor decimal→binario
├── README.md            # Este archivo
├── .gitignore
└── CLAUDE.md            # Guía para Claude Code
```

---

## Licencia

Uso libre para fines personales, educativos y de preparacionismo. Sin restricciones de distribución.
