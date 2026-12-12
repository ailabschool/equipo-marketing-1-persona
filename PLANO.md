# El plano completo · Equipo de Marketing de 1 Persona

36 agentes de IA. 7 áreas de 5 agentes y un orquestador (Claude Code). Tú solo apruebas.

![Plano del sistema](docs/plano.png)

## Cómo se lee

1. **Arriba, las herramientas** que ya usas: tu CRM, tu calendario, tus redes, tu correo.
2. **Tres bases:** el sistema de registro (`registro/`), tus reglas (las escribes una vez) y el conocimiento del negocio (`conocimiento/`, 24 archivos).
3. **En el centro, Claude Code:** reparte el trabajo y te presenta el resultado.
4. **Abajo, las 7 áreas.** Cada agente tiene un solo trabajo y un proceso escrito.
5. **El pase a humano:** nada llega al público ni a un cliente sin tu OK.

## Es un ciclo, no un embudo

```
investigar → escribir → producir → TÚ APRUEBAS → publicar → atender → medir
     ↑                                                                  │
     └──────────── lo que funcionó decide la próxima semana ────────────┘
```

## 1. Investigación y contenido

Encuentra de qué hablar y lo escribe.

| # | Agente | Qué hace | Herramienta del plano | Entrega |
|---|---|---|---|---|
| 1 | [Detector de tendencias](.claude/agents/detector-de-tendencias.md) | Encontrar cada semana lo que es tendencia en el mercado del negocio y que sí tiene que ver con lo que vende. | Claude | `trabajo/investigacion/tendencias-AAAA-SS.md` |
| 2 | [Investigador de audiencia](.claude/agents/investigador-de-audiencia.md) | Averiguar qué le importa de verdad a la audiencia: sus preguntas, sus miedos y sus palabras exactas. | Claude | `trabajo/investigacion/audiencia-AAAA-SS.md` |
| 3 | [Buscador de palabras clave](.claude/agents/buscador-de-palabras-clave.md) | Encontrar cómo busca la gente lo que el negocio vende, en Google y dentro de las redes. | Claude | `trabajo/investigacion/palabras-clave.md` |
| 4 | [Redactor de posts](.claude/agents/redactor-de-posts.md) | Escribir las publicaciones de la semana con la voz de la marca, a partir de lo que encontró investigación. | Notion | `trabajo/contenido/posts/AAAA-SS-NN-titulo.md` |
| 5 | [Redactor de correos](.claude/agents/redactor-de-correos.md) | Escribir los correos de la semana (newsletter y avisos) con la misma voz que los posts. | Claude | `trabajo/contenido/correos/AAAA-SS-asunto.md` |

## 2. Estudio creativo

Hace que el contenido se vea y se oiga bien.

| # | Agente | Qué hace | Herramienta del plano | Entrega |
|---|---|---|---|---|
| 6 | [Hacedor de videos](.claude/agents/hacedor-de-videos.md) | Convertir cada guion aprobado en el plan de un video: tomas, prompts y duración. | Higgsfield | `trabajo/creativos/AAAA-SS-NN/plan-de-video.md` |
| 7 | [Diseñador gráfico](.claude/agents/disenador-grafico.md) | Preparar las imágenes: carruseles, portadas y gráficos, siempre con la identidad de la marca. | Canva | `trabajo/creativos/AAAA-SS-NN/diseno.md` |
| 8 | [Voz en off](.claude/agents/voz-en-off.md) | Preparar la narración de cada video: el texto final para locución y las indicaciones de voz. | ElevenLabs | `trabajo/creativos/AAAA-SS-NN/locucion.md` |
| 9 | [Editor](.claude/agents/editor.md) | Armar la pieza final: orden de tomas, subtítulos, música y versión para cada red. | Higgsfield | `trabajo/creativos/AAAA-SS-NN/hoja-de-edicion.md` |
| 10 | [Mesa de aprobación](.claude/agents/mesa-de-aprobacion.md) | Juntar todo lo que está listo y ponerlo frente al dueño para que diga sí, no o cámbialo. | WhatsApp | `registro/aprobaciones.md` |

## 3. Distribución y comunidad

Publica lo aprobado y atiende a la gente.

| # | Agente | Qué hace | Herramienta del plano | Entrega |
|---|---|---|---|---|
| 11 | [Programador](.claude/agents/programador.md) | Acomodar las piezas aprobadas en el calendario: qué día, a qué hora y en qué canal. | Notion | `registro/calendario.md` |
| 12 | [Publicador de cortos](.claude/agents/publicador-de-cortos.md) | Dejar cada video corto y carrusel listo para publicar en Instagram, TikTok y Shorts. | Instagram | `trabajo/distribucion/AAAA-MM-DD-titulo/` |
| 13 | [Publicador de largos](.claude/agents/publicador-de-largos.md) | Dejar cada video largo listo para YouTube: título, descripción, capítulos y miniatura. | YouTube | `trabajo/distribucion/AAAA-MM-DD-titulo/` |
| 14 | [Comentarios y DM](.claude/agents/comentarios-y-dm.md) | Contestar cada comentario y mensaje con el tono de la marca, y detectar a quien quiere comprar. | Instagram | `trabajo/distribucion/respuestas-AAAA-MM-DD.md` |
| 15 | [Escalamiento](.claude/agents/escalamiento.md) | Avisar al dueño, de inmediato y en pocas líneas, cuando pasa algo que la IA no debe resolver sola. | WhatsApp | `registro/bitacora.md` |

## 4. Email y seguimiento

Convierte seguidores en contactos y los mantiene cerca.

| # | Agente | Qué hace | Herramienta del plano | Entrega |
|---|---|---|---|---|
| 16 | [Newsletter](.claude/agents/newsletter.md) | Armar el envío semanal a la lista: el correo final, el segmento y la hora. | HubSpot | `trabajo/email/newsletter-AAAA-SS.md` |
| 17 | [Secuencias](.claude/agents/secuencias.md) | Escribir y mantener las series automáticas de correos: bienvenida, después de la cita y después de la compra. | HubSpot | `trabajo/email/secuencias/nombre.md` |
| 18 | [Imán de leads](.claude/agents/iman-de-leads.md) | Crear el regalo que la gente recibe a cambio de sus datos: guía, lista, plantilla o plano. | Canva | `trabajo/email/imanes/nombre.md` |
| 19 | [Segmentador](.claude/agents/segmentador.md) | Ordenar a los contactos en grupos para que cada quien reciba lo que le sirve. | HubSpot | `trabajo/email/segmentos-AAAA-MM-DD.md` |
| 20 | [Recuperación](.claude/agents/recuperacion.md) | Volver a hablar con quien se quedó a medias: preguntó y no compró, o compró y no ha vuelto. | HubSpot | `trabajo/email/recuperacion-AAAA-MM-DD.md` |

## 5. Leads y citas

Convierte conversaciones en citas y en ventas.

| # | Agente | Qué hace | Herramienta del plano | Entrega |
|---|---|---|---|---|
| 21 | [Captador de leads](.claude/agents/captador-de-leads.md) | Registrar a toda persona que muestra interés, venga de donde venga. | WhatsApp | `registro/leads.csv` |
| 22 | [Calificador](.claude/agents/calificador.md) | Decidir qué tan cerca está cada lead de comprar, para que el dueño hable primero con los correctos. | Claude | `registro/leads.csv` |
| 23 | [Agendador de citas](.claude/agents/agendador-de-citas.md) | Proponer horarios y dejar la cita registrada. | HubSpot | `registro/calendario.md` |
| 24 | [Recordatorios](.claude/agents/recordatorios.md) | Que nadie olvide su cita ni su pedido. | WhatsApp | `trabajo/leads/recordatorios-AAAA-MM-DD.md` |
| 25 | [Link de pago](.claude/agents/link-de-pago.md) | Preparar el mensaje de cobro para que el dueño solo tenga que mandarlo. | HubSpot | `trabajo/leads/cobros/AAAA-MM-DD-nombre.md` |

## 6. Búsqueda y sitio web

Hace que te encuentren cuando te buscan.

| # | Agente | Qué hace | Herramienta del plano | Entrega |
|---|---|---|---|---|
| 26 | [Redactor SEO](.claude/agents/redactor-seo.md) | Escribir artículos y páginas que respondan lo que la gente busca. | Claude | `trabajo/busqueda/articulos/titulo.md` |
| 27 | [Rastreador de posiciones](.claude/agents/rastreador-de-posiciones.md) | Vigilar en qué lugar aparece el negocio para sus búsquedas importantes. | Claude | `trabajo/busqueda/posiciones-AAAA-SS.md` |
| 28 | [Actualizador de páginas](.claude/agents/actualizador-de-paginas.md) | Mantener al día los textos del sitio: precios, horarios, servicios y preguntas frecuentes. | Notion | `trabajo/busqueda/cambios-al-sitio-AAAA-MM-DD.md` |
| 29 | [Reciclador](.claude/agents/reciclador.md) | Sacarle más jugo a lo que ya funcionó: un buen post se vuelve correo, artículo, carrusel y guion. | Claude | `trabajo/contenido/posts/` |
| 30 | [Formularios](.claude/agents/formularios.md) | Que pedir informes sea fácil: formularios cortos que mandan cada dato a su lugar. | HubSpot | `trabajo/busqueda/formularios/nombre.md` |

## 7. El ciclo de análisis

Mide qué trajo dinero y lo regresa al contenido de la próxima semana.

| # | Agente | Qué hace | Herramienta del plano | Entrega |
|---|---|---|---|---|
| 31 | [Analista de posts](.claude/agents/analista-de-posts.md) | Saber qué publicaciones funcionaron y por qué. | Claude | `trabajo/analisis/posts-AAAA-SS.md` |
| 32 | [Rastreador de llamadas](.claude/agents/rastreador-de-llamadas.md) | Conectar cada cita o llamada con la publicación que la trajo. | HubSpot | `trabajo/analisis/citas-AAAA-SS.md` |
| 33 | [Rastreador de ingresos](.claude/agents/rastreador-de-ingresos.md) | Conectar las ventas con el marketing que las originó. | HubSpot | `trabajo/analisis/ingresos-AAAA-SS.md` |
| 34 | [Analista de correo](.claude/agents/analista-de-correo.md) | Saber qué correos se abren, cuáles generan respuesta y cuáles hacen que la gente se vaya. | HubSpot | `trabajo/analisis/correo-AAAA-SS.md` |
| 35 | [Alimentador del ciclo](.claude/agents/alimentador-del-ciclo.md) | Cerrar el ciclo: convertir los números de la semana en instrucciones para la siguiente. | Notion | `conocimiento/reportes/aprendizajes.md` |

## 36. Claude Code (el orquestador)

Corre todo, conectado a tu CRM, tu calendario y tus canales. Sus instrucciones están en [`CLAUDE.md`](CLAUDE.md).

| Comando | Para qué |
|---|---|
| `/instalar` | Entrevista de 15 minutos para llenar el conocimiento de tu negocio. Una sola vez. |
| `/semana` | Corre el ciclo completo y se detiene en la mesa de aprobación. |
| `/aprobar` | Ves cada pieza y dices: aprobar, cambiar o descartar. |
| `/marketing-status` | El tablero del día en 5 números. |
| `/pagina-de-la-manana` | Una sola página: qué funcionó, qué se agendó y qué sigue. |
| `/cierre-semanal` | Mide la semana y deja el encargo de la siguiente. |
| `/dia` | Rutina diaria: comentarios, mensajes, leads, citas y recordatorios. |
| `/auditoria` | Diagnóstico inicial: qué funciona, qué falta, por dónde empezar. |
| `/lanzamiento` | Campaña de 7 a 14 días para una promoción o fecha especial. |
| `/ingenieria-inversa` | Desarma un video de referencia y lo adapta a tu negocio. |

## Las 20 skills

Los agentes son el **quién**; las skills son el **cómo**. Cada agente trae precargado su método: ganchos, guion, carrusel, copy, voz de marca, tendencias, audiencia, palabras clave, correo, secuencias, imán de leads, respuestas, leads y citas, brief creativo, revisión de calidad, métricas, ingeniería inversa, calendario, reciclaje y manejo de quejas. Catálogo completo en [`SKILLS.md`](SKILLS.md).

## Los 7 flujos

Ciclo semanal · vida de una pieza · de comentario a respuesta · de lead a venta · palabra clave a cita · pase a humano · ciclo de análisis. Dibujados en [`docs/FLUJOS.md`](docs/FLUJOS.md).

## Lo que ves cada mañana

Una sola página con tres bloques: **qué funcionó**, **qué se agendó** y **qué sigue**.

## Pase a humano

- **Tú apruebas** todo lo que se publica o se envía.
- **Tus clientes** siempre pueden pedir hablar con una persona.
- **Tu audiencia** recibe respuestas con tu tono, y las delicadas te llegan a ti.

## Qué interrumpe el ciclo

| Señal | Qué pasa |
|---|---|
| Un cliente pide a una persona | Se detiene la conversación y te avisan. |
| Comentario enojado | No se contesta solo: te llega con una propuesta de respuesta. |
| Post con dato riesgoso | Regresa al redactor o espera tu decisión. |
| Un post se vuelve viral | Te avisan para que decidas cómo aprovecharlo. |
| Lead caliente | Te llega de inmediato con lo que pidió. |
| Se acaban los créditos | Se detiene la producción; nadie gasta de más. |

## El conocimiento: 24 archivos

| Carpeta | Archivos |
|---|---|
| `/voz` | tono · frases sí y no · ejemplos · identidad visual |
| `/oferta` | productos y precios · promociones · garantías · formas de pago |
| `/reglas` | aprobación · escalamiento · horarios · calificación · presupuesto |
| `/audiencia` | cliente ideal · preguntas frecuentes · objeciones · segmentos |
| `/contenido` | pilares · formatos · ganchos · calendario base |
| `/cumplimiento` | claims prohibidos · correo y datos |
| `/reportes` | aprendizajes |

---

**La IA mueve la información. Tú mueves la marca y el presupuesto.**

Hecho por [AI Lab School](https://www.instagram.com/ai_lab_school/).
