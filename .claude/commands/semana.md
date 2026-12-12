---
description: Corre el ciclo semanal completo hasta la mesa de aprobación
argument-hint: "[indicaciones para esta semana, opcional]"
---
Corre el ciclo de la semana siguiendo `CLAUDE.md` y `docs/FLUJOS.md` (flujo 1).

1. Revisa que `conocimiento/` no tenga la marca «EJEMPLO». Si la tiene, detente y pide `/instalar`.
2. Lee `conocimiento/reportes/aprendizajes.md` y el último encargo del `alimentador-del-ciclo` en `trabajo/analisis/`.
3. Lanza en paralelo: `detector-de-tendencias`, `investigador-de-audiencia`, `buscador-de-palabras-clave`.
4. Arma el plan de la semana con la skill `calendario-editorial` y muéstraselo al dueño en una tabla. Si pide cambios, ajústalo antes de escribir.
5. Lanza `redactor-de-posts` y `redactor-de-correos`. Cantidad de piezas: la de `conocimiento/contenido/calendario-base.md`.
6. Lanza el estudio creativo solo para las piezas que necesiten imagen, video o voz.
7. Lanza `mesa-de-aprobacion` (skill `revision-de-calidad`).
8. **Detente.** Muestra la lista de piezas esperando OK y pide `/aprobar`.

Indicaciones del dueño para esta semana: $ARGUMENTS

No programes ni publiques nada en este comando.
