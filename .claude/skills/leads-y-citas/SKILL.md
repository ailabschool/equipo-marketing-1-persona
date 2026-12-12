---
name: leads-y-citas
description: Registra, califica y da seguimiento a leads; propone y confirma citas; redacta recordatorios y mensajes de cobro. Úsala para todo lo que pasa entre «me interesa» y «ya pagué».
---

# Leads y citas

## Antes de empezar, lee
- `registro/leads.csv` y `registro/calendario.md`
- `conocimiento/reglas/calificacion.md` y `horarios.md`
- `conocimiento/oferta/productos-y-precios.md` y `formas-de-pago.md`
- `conocimiento/cumplimiento/correo-y-datos.md`

## El camino de un lead
```
nuevo → calificado (caliente / tibio / frío) → con cita → cotizado → cobro enviado → ganado
                                                                   └→ perdido (con motivo)
```
Cada cambio de estado se anota en `registro/leads.csv` con fecha.

## 1. Registrar
Una fila por persona. Campos mínimos: fecha, nombre, canal, qué pidió, **publicación de origen**, estado. Sin duplicados: si ya existe, se actualiza.
El origen es obligatorio: sin él no se puede saber qué contenido vende.

## 2. Calificar
Aplica `conocimiento/reglas/calificacion.md`. Escribe **una línea de por qué**.

| Calificación | Señal | Tiempo de respuesta |
|---|---|---|
| Caliente | Fecha, cantidad, presupuesto o pide pagar | Avisar al dueño de inmediato |
| Tibio | Pregunta precio o disponibilidad | El mismo día; seguimiento a los 2 días |
| Frío | Solo reacciona | No se persigue |

## 3. Agendar
- Ofrece **dos o tres horarios** dentro de `horarios.md`.
- Confirma con día, hora y lugar o enlace.
- Registra en `registro/calendario.md`.

## 4. Recordar
- Un día antes y dos horas antes.
- Solo en horario permitido.
- Si no confirma, se avisa al dueño; no se insiste más de una vez.

## 5. Cobrar (solo se prepara)
- Resumen del pedido con precios de `conocimiento/oferta`.
- Mensaje con un espacio para el link.
- **El agente no crea links, no cobra y no mueve dinero.** El dueño genera y envía.

## Datos
Guarda solo lo necesario. Nunca tarjetas, documentos ni datos de salud. Si alguien los manda, avisa al dueño y no los copies.

## Formato de entrega
```
LEADS NUEVOS: | Nombre | Canal | Pidió | Origen | Calificación | Por qué | Siguiente paso |
CITAS PROPUESTAS:
RECORDATORIOS DE HOY: (texto listo)
COBROS POR ENVIAR: (resumen + mensaje)
PARA EL DUEÑO AHORA:
```

## Skills relacionadas
`respuestas-comentarios-y-dm`, `secuencias-de-correo`, `metricas-y-aprendizajes`

Ejemplo completo: [ejemplo.md](ejemplo.md)
