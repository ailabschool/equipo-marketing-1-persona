# Conectar herramientas (modo conectado)

## Primero: no es obligatorio
En **modo archivos** el sistema ya te entrega todo escrito y ordenado. Conectar herramientas ahorra el copiar y pegar, pero agrega riesgo. Hazlo cuando ya confíes en lo que produce.

## Cómo se conecta una herramienta a Claude Code
Claude Code se conecta a servicios externos por medio de **conectores (servidores MCP)**. Cada herramienta tiene, o no, su conector; revisa la documentación de la herramienta y la de Claude Code: <https://code.claude.com/docs/en/mcp>.

Este repositorio **no incluye** conectores ni llaves. No pongas contraseñas ni llaves dentro de los archivos del proyecto.

## Qué conectar, en orden de menor a mayor riesgo

| Orden | Qué | Para qué | Riesgo |
|---|---|---|---|
| 1 | Hoja de cálculo o base de notas | Calendario, leads y métricas fuera de la carpeta | Bajo |
| 2 | Métricas de redes (solo lectura) | Que el viernes no tengas que pegar números | Bajo |
| 3 | Calendario | Ver y proponer citas | Medio |
| 4 | CRM | Registrar leads y seguimiento | Medio |
| 5 | Generadores de imagen, video y voz | Producir creativos | Medio: gastan créditos |
| 6 | Correo | Dejar envíos como borrador | Alto |
| 7 | Publicación en redes | Programar posts | Alto |
| 8 | Mensajes a clientes | Responder | Muy alto |

Las herramientas del plano (Notion, HubSpot, Canva, Higgsfield, ElevenLabs, WhatsApp, Instagram, TikTok, YouTube, LinkedIn) son sugerencias. Usa las que ya tengas.

## Reglas al conectar
1. **Empieza en solo lectura** siempre que se pueda.
2. **Borrador antes que envío:** que el agente deje el correo o el post como borrador y tú aprietes el botón.
3. **Nada de cobros:** el sistema no crea links de pago ni mueve dinero, conectado o no.
4. **Topes:** escribe el límite de créditos en `conocimiento/reglas/presupuesto.md`.
5. **Autoriza por tipo:** en `conocimiento/reglas/aprobacion.md` decide qué respuestas pueden salir solas. Empieza por horarios y dirección.
6. **Revisa la bitácora** cada semana.

## Qué cambia en los agentes
Nada en sus archivos. Cada agente ya dice: «Si la herramienta está conectada, úsala; si no, trabaja en modo archivos». La regla de aprobación es la misma en los dos modos.
