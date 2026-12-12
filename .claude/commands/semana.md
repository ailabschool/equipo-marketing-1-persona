---
description: Corre el ciclo semanal completo hasta la mesa de aprobación
---
Corre el ciclo de la semana siguiendo `CLAUDE.md`.

1. Revisa que `conocimiento/` no tenga la marca «EJEMPLO». Si la tiene, detente y pide `/instalar`.
2. Lee `conocimiento/reportes/aprendizajes.md` y el último encargo del `alimentador-del-ciclo`.
3. Lanza en paralelo: `detector-de-tendencias`, `investigador-de-audiencia`, `buscador-de-palabras-clave`.
4. Con eso, lanza `redactor-de-posts` y `redactor-de-correos`. Cantidad de piezas: la que marca `conocimiento/contenido/calendario-base.md`. $ARGUMENTS
5. Lanza el estudio creativo para las piezas que necesiten imagen, video o voz.
6. Lanza `mesa-de-aprobacion`.
7. **Detente.** Muestra al dueño la lista de piezas esperando su OK y dile que use `/aprobar`.

No programes ni publiques nada en este comando.
