---
name: voz-de-marca
description: Extrae y aplica la voz de la marca a partir de textos reales del negocio, y revisa que una pieza suene a la marca. Úsala al instalar el sistema, cuando el dueño diga «esto no suena a mí» o antes de entregar cualquier texto.
---

# Voz de marca

## Para qué
Que todo lo que escriben 35 agentes suene a una sola persona: el negocio.

## A. Extraer la voz (al instalar o al actualizar)
1. Pide de 5 a 10 textos reales: publicaciones, mensajes a clientes, respuestas a comentarios. Mejor los que el dueño escribió sin pensar mucho.
2. Mide en esos textos:
   - Largo promedio de frase.
   - Trato: tú o usted.
   - Palabras que se repiten.
   - Uso de emojis, signos y mayúsculas.
   - Cómo saluda y cómo se despide.
   - Qué hace cuando hay un problema.
3. Escribe la voz en `conocimiento/voz/tono.md` como reglas que se puedan comprobar («frases de menos de 12 palabras»), no como adjetivos («cercana y profesional»).
4. Llena `frases-si-y-no.md` con frases literales.
5. Guarda los 3 a 5 mejores textos en `ejemplos.md`.
6. Enséñale el resultado al dueño y corrige lo que diga.

## B. Revisar una pieza
Compara la pieza contra `tono.md` y `frases-si-y-no.md`:

| Revisión | Pasa si |
|---|---|
| Trato | Usa el mismo trato que la marca |
| Largo de frase | Dentro del rango |
| Frases prohibidas | Ninguna aparece |
| Palabras de la marca | Aparece al menos una de las «sí decimos» |
| Prueba del desconocido | Si quitas el logo, ¿se sabe de quién es? |

Si falla dos o más, reescribe; no parches.

## Señales de texto genérico (reescribe si aparecen)
- «En el mundo de hoy», «sabemos lo importante que es», «no es solo un ___, es una experiencia».
- Tres adjetivos seguidos.
- Preguntas retóricas al inicio y al final.
- Signos de admiración en cada frase.

## Formato de entrega (revisión)
```
PIEZA:
| Revisión | Resultado | Evidencia |
VEREDICTO: suena a la marca / reescribir
VERSIÓN CORREGIDA: (si aplica)
```

## Skills relacionadas
`copy-y-llamada-a-la-accion`, `revision-de-calidad`

Ejemplo completo: [ejemplo.md](ejemplo.md)
