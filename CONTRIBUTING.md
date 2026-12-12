# Cómo contribuir

Gracias por mejorar el sistema. Tres reglas:

1. **Español claro**, para alguien que no programa.
2. **Nada inventado como si fuera real:** los ejemplos se marcan como inventados; los datos del negocio viven en `conocimiento/`.
3. **Las tres reglas del sistema no se tocan:** es un ciclo; nada sale sin aprobación humana; la IA no mueve dinero ni decide la marca.

## Una skill nueva
Carpeta `.claude/skills/<nombre-en-minusculas-con-guiones>/` con:
- `SKILL.md` con `name` y `description` (qué hace y cuándo usarla) y estas secciones: Antes de empezar, lee · Método · Formato de entrega · Errores comunes · Skills relacionadas.
- `ejemplo.md` resuelto para la pastelería.
Agrégala a `SKILLS.md`.

## Un agente nuevo
El plano tiene 36 y coincide con el video. Antes de agregar otro, revisa si es una skill para un agente que ya existe.

## Antes de mandar tu cambio
```
python3 scripts/validar.py
```
Y corre los casos de `pruebas/casos.md` que toquen tu cambio.
