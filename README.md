# Equipo de Marketing de 1 Persona

**36 agentes de IA en 7 áreas, orquestados por Claude Code. Tú solo apruebas.**

Este es el sistema del video de [AI Lab School](https://www.instagram.com/ai_lab_school/): el plano completo y todo lo necesario para montarlo en tu negocio, sin programar.

![Plano del sistema](docs/plano.png)

## Qué incluye

| | Cuántos | Dónde | Qué es |
|---|---|---|---|
| **Agentes** | 35 + orquestador | `.claude/agents/`, [`CLAUDE.md`](CLAUDE.md) | Quién hace cada trabajo. Ver [`PLANO.md`](PLANO.md) |
| **Skills** | 20 | `.claude/skills/` | Cómo se hace bien cada trabajo. Ver [`SKILLS.md`](SKILLS.md) |
| **Comandos** | 10 | `.claude/commands/` | Lo que tú escribes para arrancar un flujo |
| **Flujos** | 7 | [`docs/FLUJOS.md`](docs/FLUJOS.md) | Quién trabaja, en qué orden y dónde decides tú |
| **Conocimiento** | 24 archivos | `conocimiento/` | Lo que tu negocio es. Viene con una pastelería de ejemplo |
| **Registro** | 7 archivos | `registro/` | Calendario, aprobaciones, leads, ventas, métricas, bitácora |
| **Ejemplo completo** | 1 semana | [`ejemplos/semana-pasteleria/`](ejemplos/semana-pasteleria/README.md) | Cada entrega resuelta, de la investigación al cierre |
| **Pruebas** | 12 casos | [`pruebas/casos.md`](pruebas/casos.md) | Para comprobar que se comporta como debe |

## Empieza aquí

1. **[Guía de inicio](docs/GUIA-DE-INICIO.md)** — de la descarga a tu primera semana aprobada.
2. **[El plano completo](PLANO.md)** — los 36 agentes, qué hace cada uno y qué entrega.
3. **[Una semana resuelta](ejemplos/semana-pasteleria/README.md)** — para ver el estándar antes de usarlo.

```
/instalar              ← una vez: entrevista de 15 minutos
/auditoria             ← qué ya funciona y por dónde empezar
/semana                ← cada lunes: investigar, escribir, producir
/aprobar               ← tú decides pieza por pieza
/dia                   ← cada día: comentarios, leads, citas
/pagina-de-la-manana   ← qué funcionó, qué se agendó, qué sigue
/cierre-semanal        ← cada viernes: más de, menos de, prueba
/lanzamiento           ← campaña para una promoción o fecha
/ingenieria-inversa    ← adapta un video que funcionó, sin copiarlo
/marketing-status      ← el tablero en 5 números
```

## Las 7 áreas

| # | Área | Qué resuelve |
|---|---|---|
| 1 | Investigación y contenido | De qué hablar, y escribirlo |
| 2 | Estudio creativo | Video, imagen, voz y la mesa de aprobación |
| 3 | Distribución y comunidad | Publicar lo aprobado y contestar a la gente |
| 4 | Email y seguimiento | Newsletter, secuencias, imán de leads |
| 5 | Leads y citas | Captar, calificar, agendar, recordar, preparar el cobro |
| 6 | Búsqueda y sitio web | Que te encuentren cuando te buscan |
| 7 | El ciclo de análisis | Qué trajo dinero, y regresarlo al contenido |

## Así fluye una semana

```mermaid
flowchart LR
    A["Investigar"] --> B["Escribir"] --> C["Producir"] --> D["TÚ APRUEBAS"]:::alto --> E["Publicar"] --> F["Atender"] --> G["Medir"]
    G -- "más de · menos de · prueba" --> A
    classDef alto fill:#FFE3E0,stroke:#FF2D2D,stroke-width:2px,color:#0B1F44
```

Los 7 flujos completos están en [`docs/FLUJOS.md`](docs/FLUJOS.md).

## Las 3 reglas

1. **Es un ciclo, no un embudo.**
2. **Nada se publica ni se envía hasta que tú lo apruebas.**
3. **La IA mueve la información. Tú mueves la marca y el presupuesto.**

## Qué esperar (sin promesas)

- **Funciona desde el primer día en modo archivos:** los agentes te dejan todo escrito y ordenado, y tú publicas. No hay que conectar nada.
- **Modo conectado, cuando quieras:** [`docs/CONECTAR-HERRAMIENTAS.md`](docs/CONECTAR-HERRAMIENTAS.md). Las herramientas del plano son sugerencias.
- **Es tan bueno como tu `conocimiento/`.** Dedícale tiempo a `/instalar`.
- **No hay que montar todo de golpe:** [`docs/PLAN-30-DIAS.md`](docs/PLAN-30-DIAS.md).
- **No garantiza resultados** ni se ha medido en negocios reales. Ordena el trabajo; tú decides.

## Más guías

- [Adaptar a tu giro](docs/ADAPTAR-A-TU-GIRO.md) · restaurante, estética, inmobiliaria, tienda en línea, consultoría, gimnasio, escuela
- [Preguntas frecuentes](docs/PREGUNTAS-FRECUENTES.md)
- [Glosario](docs/GLOSARIO.md)
- [Cómo se hizo](docs/COMO-SE-HIZO.md) · los repositorios que estudiamos y qué patrón tomamos de cada uno
- [Cambios](CHANGELOG.md) · [Cómo contribuir](CONTRIBUTING.md)

## ¿Quieres que lo montemos contigo?

En [AI Lab School](https://www.instagram.com/ai_lab_school/) enseñamos a dueños de negocio y profesionales a construir sistemas como este, sin programar. Escríbenos por mensaje directo en Instagram.

## Licencia

MIT. Úsalo, cámbialo y compártelo. Ver [`LICENSE`](LICENSE).
