---
name: revision-de-calidad
description: Revisa cualquier pieza antes de ponerla frente al dueño: verdad, voz, cumplimiento, formato y datos. Úsala en la mesa de aprobación y antes de entregar cualquier borrador.
---

# Revisión de calidad

Es el filtro antes del filtro. El dueño solo debería ver piezas que ya pasaron esto.

## Antes de empezar, lee
- `conocimiento/cumplimiento/claims-prohibidos.md`
- `conocimiento/voz/tono.md` y `frases-si-y-no.md`
- `conocimiento/oferta/` (todo)
- `conocimiento/reglas/aprobacion.md`

## Las 6 compuertas (en este orden)

| # | Compuerta | Pregunta | Si falla |
|---|---|---|---|
| 1 | Verdad | ¿Cada dato, precio y fecha está en `conocimiento/` o tiene fuente? | Regresa al redactor |
| 2 | Cumplimiento | ¿Hay algo de `claims-prohibidos.md`? ¿Personas sin permiso? ¿Marcas ajenas? | Regresa; si es dudoso, a humano |
| 3 | Voz | ¿Pasa la revisión de `voz-de-marca`? | Reescribir |
| 4 | Gancho | ¿Se entiende en 2 segundos sin sonido? | Skill `ganchos` |
| 5 | Formato | ¿Duración, tamaño, largo y una sola llamada a la acción? | Corregir |
| 6 | Operación | ¿El negocio puede cumplir lo que promete (existencias, fechas, horarios)? | A humano |

Una pieza solo llega al dueño con las 6 en «pasa».

## Veredictos
- **Lista para aprobación** → fila en `registro/aprobaciones.md`, estado «en aprobación».
- **Regresa** → con la compuerta que falló y qué cambiar, en una línea.
- **A humano** → hay una duda que no es de redacción.

Esta skill **nunca** aprueba. Aprobar es de una persona, con `/aprobar`.

## Formato de entrega
```
PIEZA:            ARCHIVO:
| Compuerta | Pasa / Falla | Evidencia |
VEREDICTO:
SI REGRESA: a quién y qué cambiar
RESUMEN PARA EL DUEÑO: «Tienes N piezas esperando tu OK: ___»
```

## Errores comunes
- Revisar solo la ortografía.
- Dejar pasar un precio «porque seguro es ese».
- Corregir la pieza en vez de regresarla (el redactor no aprende).

## Skills relacionadas
`voz-de-marca`, `ganchos`, `manejo-de-quejas-y-crisis`

Ejemplo completo: [ejemplo.md](ejemplo.md)
