# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Terminal tool for preppers to convert and encode data without internet access. No external dependencies — pure Python 3 standard library only.

## Running

```bash
python convertidor.py
```

`Binario.py` is the original single-purpose script (decimal → binary). `convertidor.py` is the full featured tool.

## Architecture

`convertidor.py` is a single-file application with this structure:

- **UI layer** — ANSI color constants, box-drawing helpers (`caja_top/mid/bot`, `titulo_seccion`, `mostrar_resultado`, `pedir_input`). Width is fixed at `ANCHO = 62` chars.
- **Data tables** — `MORSE` dict (char → code) with `MORSE_INV` reverse lookup; `NATO` dict (char → phonetic word).
- **Conversion functions** — pure functions, no side effects:
  - `dec_a_bin(n)` — handles 0 and negatives
  - `todas_las_bases(n)` → list of (label, value) pairs for Dec/Bin/Oct/Hex
  - `texto_a_morse` / `morse_a_texto` — space-separated codes, `/` as word separator
  - `texto_a_binario` / `binario_a_texto` — 8-bit groups per character
  - `dd_a_dms(grados, tipo)` / `dms_a_dd(g, m, s, dir)` — GPS coordinate conversion
  - `cesar(texto, desp, descifrar)` / `rot13(texto)` — basic ciphers
- **Menu functions** — `menu_numerico`, `menu_texto_codigo`, `menu_gps`, `menu_cifrado`, `menu_nato` each follow the same pattern: `while True` loop, `header()`, options, `pedir_input`, dispatch, `pausa()`.
- **Entry point** — `menu_principal()` wrapped in `KeyboardInterrupt` handler.

## Adding a new module

1. Write pure conversion functions.
2. Write a `menu_xxx()` function following the existing pattern.
3. Add an `opcion_menu(N, ...)` entry in `menu_principal()` and wire the `elif op == "N"` branch.
