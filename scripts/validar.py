#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Revisa que el repositorio esté completo. Uso: python3 scripts/validar.py"""
import os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errores = []

def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()

def frontmatter(texto):
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    return m.group(1) if m else None

def campo(fm, nombre):
    m = re.search(rf"^{nombre}:\s*(.+)$", fm, re.M)
    return m.group(1).strip() if m else None

# --- skills ---
dir_skills = os.path.join(RAIZ, ".claude", "skills")
skills = sorted(d for d in os.listdir(dir_skills) if os.path.isdir(os.path.join(dir_skills, d)))
for s in skills:
    ruta = os.path.join(dir_skills, s, "SKILL.md")
    if not os.path.exists(ruta):
        errores.append(f"skill {s}: falta SKILL.md"); continue
    fm = frontmatter(leer(ruta))
    if not fm:
        errores.append(f"skill {s}: falta el encabezado"); continue
    if campo(fm, "name") != s:
        errores.append(f"skill {s}: name no coincide con la carpeta")
    desc = campo(fm, "description") or ""
    if not (20 <= len(desc) <= 1024):
        errores.append(f"skill {s}: description de {len(desc)} caracteres")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", s):
        errores.append(f"skill {s}: nombre no válido")
    if not os.path.exists(os.path.join(dir_skills, s, "ejemplo.md")):
        errores.append(f"skill {s}: falta ejemplo.md")

# --- agentes ---
dir_ag = os.path.join(RAIZ, ".claude", "agents")
agentes = sorted(f for f in os.listdir(dir_ag) if f.endswith(".md"))
nombres = set()
for a in agentes:
    texto = leer(os.path.join(dir_ag, a))
    fm = frontmatter(texto)
    if not fm:
        errores.append(f"agente {a}: falta el encabezado"); continue
    nombre = campo(fm, "name")
    if nombre in nombres:
        errores.append(f"agente {a}: nombre repetido")
    nombres.add(nombre)
    if not campo(fm, "description"):
        errores.append(f"agente {a}: falta description")
    for sk in re.findall(r"^\s+-\s+([a-z0-9-]+)$", fm, re.M):
        if sk not in skills:
            errores.append(f"agente {a}: precarga la skill «{sk}», que no existe")
    if "aprobado" not in texto:
        errores.append(f"agente {a}: no menciona la regla de aprobación")

# --- comandos y conocimiento ---
comandos = [f for f in os.listdir(os.path.join(RAIZ, ".claude", "commands")) if f.endswith(".md")]
conocimiento = []
for base, _, archivos in os.walk(os.path.join(RAIZ, "conocimiento")):
    conocimiento += [a for a in archivos if a.endswith(".md")]

esperado = {"agentes": (len(agentes), 35), "skills": (len(skills), 20),
            "comandos": (len(comandos), 10), "conocimiento": (len(conocimiento), 24)}
for nombre, (hay, debe) in esperado.items():
    if hay != debe:
        errores.append(f"{nombre}: hay {hay}, deberían ser {debe}")

# --- enlaces relativos en archivos .md ---
for base, dirs, archivos in os.walk(RAIZ):
    dirs[:] = [d for d in dirs if d != ".git"]
    for a in archivos:
        if not a.endswith(".md"):
            continue
        ruta = os.path.join(base, a)
        for enlace in re.findall(r"\]\(([^)#\s]+)\)", leer(ruta)):
            if re.match(r"^(https?:|mailto:)", enlace):
                continue
            destino = os.path.normpath(os.path.join(base, enlace))
            if not os.path.exists(destino):
                errores.append(f"{os.path.relpath(ruta, RAIZ)}: enlace roto → {enlace}")

for nombre, (hay, _) in esperado.items():
    print(f"{nombre}: {hay}")
if errores:
    print(f"\n{len(errores)} problema(s):")
    for e in errores:
        print(" -", e)
    sys.exit(1)
print("\nTodo en orden.")
