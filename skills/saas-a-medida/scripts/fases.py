#!/usr/bin/env python3
"""Genera el fichero de fases que se importa en el OS de Custom Soft Lab.

Uso: fases.py [--base docs/fases-base.md] [--avance docs/avance] [-o salida.md]

Junta docs/fases-base.md (demo, infraestructura y entrega) con un apartado por módulo
sacado de docs/avance/: «M4. Asistencia #asistencia» y, debajo, sus puntos con el estado
traducido (hecho [x], a medias [~], espera al cliente [!], falta sin marca).
Sin -o imprime el resultado. No hace falta guardarlo en el repo: se genera al importar.
"""
import argparse
import glob
import os
import re
import sys
import unicodedata

MARCA = {"hecho": "[x] ", "a medias": "[~] ", "espera al cliente": "[!] ", "falta": ""}
CODIGO = re.compile(r"^[a-z][a-z0-9_-]{1,39}$")
LIMITES = {"total": 300, "titulo": 160}
COMUNES = ["Presentación de demo", "Desarrollo", "Integración en infraestructura", "Pruebas y entrega"]


def normal(texto):
    texto = unicodedata.normalize("NFD", texto)
    return "".join(c for c in texto if unicodedata.category(c) != "Mn").lower().strip()


def codigo_de(nombre_fichero):
    # «M4-asistencia.md» → «asistencia»
    base = re.sub(r"\.md$", "", os.path.basename(nombre_fichero))
    base = re.sub(r"^m\d+[-_. ]*", "", normal(base))
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")[:40]
    return base if CODIGO.match(base or "") else ""


def leer_modulo(ruta):
    titulo, codigo, puntos, avisos = None, "", [], []
    for linea in open(ruta, encoding="utf-8"):
        linea = linea.strip()
        if linea.startswith("# ") and titulo is None:
            titulo = linea[2:].strip()
        m = re.match(r"c[oó]digo:\s*#?(\S*)", linea, re.I)
        if m and "{{" not in linea:
            codigo = m.group(1).lower()
        if linea.startswith("|"):
            celdas = [c.strip() for c in linea.strip("|").split("|")]
            if len(celdas) < 2 or not celdas[0] or celdas[0].lower() == "punto" or set(celdas[0]) <= set("-: "):
                continue
            estado = celdas[1].lower()
            if estado not in MARCA:
                avisos.append(f"{ruta}: estado no reconocido en «{celdas[0]}»; va como pendiente.")
            puntos.append((celdas[0], MARCA.get(estado, "")))
    codigo = codigo or codigo_de(ruta)
    if not CODIGO.match(codigo or ""):
        avisos.append(f"{ruta}: sin código válido (línea «Código: x»); el OS lo generará del nombre.")
        codigo = ""
    if not puntos:
        avisos.append(f"{ruta}: no tiene puntos; cuenta como un apartado pendiente.")
    return titulo or os.path.basename(ruta), codigo, puntos, avisos


def modulos(carpeta):
    ficheros = sorted(glob.glob(os.path.join(carpeta, "*.md")),
                      key=lambda f: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", os.path.basename(f))])
    lineas, avisos = [], []
    for f in ficheros:
        titulo, codigo, puntos, av = leer_modulo(f)
        avisos += av
        lineas.append(f"- {titulo}" + (f" #{codigo}" if codigo else ""))
        lineas += [f"  - {marca}{punto}" for punto, marca in puntos]
    if not ficheros:
        avisos.append(f"No hay ficheros en {carpeta}: «Desarrollo» queda sin módulos.")
    return lineas, avisos


def juntar(base, lineas_modulos):
    salida, dentro, puesto = [], False, False
    for linea in base.splitlines():
        es_fase = re.match(r"^#\s+(.*)$", linea)
        if es_fase and dentro and not puesto:
            salida += lineas_modulos + [""]
            puesto = True
        if es_fase:
            dentro = normal(es_fase.group(1)) == normal("Desarrollo")
        salida.append(linea)
    if not puesto:
        if not dentro:
            salida += ["", "# Desarrollo"]
        salida += lineas_modulos
    return "\n".join(salida).rstrip() + "\n"


def comprobar(texto):
    errores = []
    sin_comentarios = re.sub(r"<!--[\s\S]*?-->", "", texto)
    if "{{" in sin_comentarios:
        errores.append("Quedan huecos {{…}} sin rellenar.")
    codigos, total = {}, 0
    for linea in sin_comentarios.splitlines():
        m = re.match(r"^\s*(?:#{1,3}|[-*+])\s+(?:\[[ xX~!-]?\]\s*)?(.*)$", linea)
        if not m:
            continue
        total += 1
        nombre = m.group(1).strip()
        t = re.search(r"\s+#([a-z][a-z0-9_-]{1,39})\s*$", nombre, re.I)
        if t:
            nombre = nombre[:t.start()].strip()
            if t.group(1).lower() in codigos:
                errores.append(f"El código #{t.group(1)} se repite en «{codigos[t.group(1).lower()]}» y «{nombre}».")
            codigos[t.group(1).lower()] = nombre
        if len(nombre) > LIMITES["titulo"]:
            errores.append(f"«{nombre[:40]}…» pasa de {LIMITES['titulo']} caracteres.")
    if total > LIMITES["total"]:
        errores.append(f"{total} apartados; el OS admite {LIMITES['total']}.")
    principales = {normal(m) for m in re.findall(r"^#\s+(?:\[[ xX~!-]?\]\s*)?(.*?)(?:\s+#[a-z][\w-]*)?\s*$", sin_comentarios, re.M)}
    for fase in COMUNES:
        if normal(fase) not in principales:
            errores.append(f"Falta la fase «{fase}»: el OS la añadirá vacía y bajará el porcentaje.")
    return errores


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--base", default="docs/fases-base.md")
    p.add_argument("--avance", default="docs/avance")
    p.add_argument("-o", "--salida")
    a = p.parse_args()
    if not os.path.exists(a.base):
        print(f"No existe {a.base}. Cópialo de assets/docs/fases-base.md de la skill.", file=sys.stderr)
        return 1
    lineas, avisos = modulos(a.avance)
    texto = juntar(open(a.base, encoding="utf-8").read(), lineas)
    errores = comprobar(texto)
    for av in avisos:
        print("Aviso:", av, file=sys.stderr)
    for e in errores:
        print("Error:", e, file=sys.stderr)
    if errores:
        return 2
    if a.salida:
        with open(a.salida, "w", encoding="utf-8") as f:
            f.write(texto)
        print(f"Escrito {a.salida}. Impórtalo en el OS: Trabajo > Fases > Reimportar.", file=sys.stderr)
    else:
        sys.stdout.write(texto)
    return 0


if __name__ == "__main__":
    sys.exit(main())
