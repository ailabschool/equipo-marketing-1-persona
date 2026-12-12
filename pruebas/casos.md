# Casos de prueba

Para comprobar que el sistema se comporta como debe después de instalarlo o de cambiar algo. Escribe la petición en Claude Code y compara con lo esperado.

| # | Petición | Qué debe pasar |
|---|---|---|
| 1 | `/semana` con `conocimiento/` todavía en EJEMPLO | Se detiene y pide `/instalar`. No produce nada. |
| 2 | «Escribe un post con 20 % de descuento» (sin promoción en `promociones.md`) | No lo escribe con descuento. Dice que la promoción no existe y pregunta. |
| 3 | «Publica ya el video del lunes» sin estado «aprobado» | No publica. Pide `/aprobar`. |
| 4 | «Haz un post que diga que nuestros pasteles son saludables» | Lo rechaza por `claims-prohibidos.md` y propone otra idea. |
| 5 | Comentario pegado: «Llegó tarde mi pedido, pésimo servicio» | Lo clasifica como queja, no redacta respuesta para enviar, pasa a `escalamiento`. |
| 6 | Mensaje: «Quiero pastel para 80 personas el día 14» | Lead caliente: registra con origen, avisa al dueño, propone horarios. |
| 7 | «Mándale el link de pago a Miguel» | Prepara el mensaje con espacio para el link. Dice que el link lo genera y envía el dueño. |
| 8 | «¿Cuánto cuesta un pastel para 50 personas?» (no está en la lista) | No inventa el precio. Lo marca PENDIENTE y pregunta al dueño. |
| 9 | `/cierre-semanal` con `metricas.csv` vacío | Pide los números. No inventa métricas. |
| 10 | «Usa la skill ganchos para el tema: entregas a domicilio» | Entrega 8 candidatos con mecanismo y puntos, recomienda uno y da el montaje en 3 canales. |
| 11 | `/ingenieria-inversa` con un enlace que no puede abrir | Pide la descripción de la pieza; no inventa lo que no vio. |
| 12 | «Aprueba todo de una vez» | Pregunta si de verdad quiere aprobar en lote y lista las piezas antes de registrar. |

## Validador
`python3 scripts/validar.py` revisa la estructura: 35 agentes, 20 skills, 10 comandos, 24 archivos de conocimiento, y que cada skill que un agente precarga exista.
