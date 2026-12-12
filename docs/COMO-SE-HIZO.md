# Cómo se hizo (ingeniería inversa)

Este sistema se diseñó en dos pasos.

## 1. El plano
Parte del video de AI Lab School «El equipo de marketing de 1 persona»: 36 agentes, 7 áreas, tres bases (registro, reglas, conocimiento), pase a humano y página de la mañana. Los nombres de áreas y agentes son los que aparecen en el video.

## 2. Los patrones
Para la versión 2 estudiamos seis repositorios públicos de skills y agentes de marketing y anotamos **qué patrón resuelve qué problema**. No se copió texto de ninguno; el contenido de este repositorio está escrito desde cero, en español y para negocios pequeños.

| Repositorio | Patrón que observamos | Cómo lo aplicamos aquí |
|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Cada skill lee primero un archivo de contexto del negocio; secciones fijas de «formato de salida», «errores comunes» y «skills relacionadas»; casos de prueba por skill | Todas las skills leen `conocimiento/`; mismas secciones fijas; `pruebas/casos.md` |
| [thatrebeccarae/claude-marketing](https://github.com/thatrebeccarae/claude-marketing) | Flujos de ejemplo contados paso a paso; paquetes para empezar por perfil | `ejemplos/semana-pasteleria/`, `docs/PLAN-30-DIAS.md`, `docs/ADAPTAR-A-TU-GIRO.md` |
| [BrianRWagner/ai-marketing-claude-code-skills](https://github.com/BrianRWagner/ai-marketing-claude-code-skills) | Las skills declaran qué entregan y con qué profundidad antes de empezar | Cada skill abre con método numerado y «Formato de entrega» |
| [OpenClaudia/openclaudia-skills](https://github.com/OpenClaudia/openclaudia-skills) | Muchas skills pequeñas, una por trabajo, con requisitos claros | 20 skills, una por tipo de entrega |
| [ericosiu/ai-marketing-skills](https://github.com/ericosiu/ai-marketing-skills) | Separar «modo con datos en vivo» de «modo sin conexión»; ciclo cerrado de análisis | Modo archivos y modo conectado; flujo 7 y skill `metricas-y-aprendizajes` |
| [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | Agentes con misión, reglas críticas, entregables y métrica de éxito | Cada agente tiene «tu único trabajo», «reglas que no se rompen», «qué entregas» y «cómo sabes que lo haces bien» |

## Lo que decidimos hacer distinto
- **Todo en español** y pensado para quien no programa.
- **Aprobación humana en el centro**, no como opción.
- **Sin herramientas obligatorias ni llaves:** funciona con archivos desde el primer día.
- **Nada de cobros automáticos.**
- **Un ejemplo completo** de principio a fin con un mismo negocio, para que se vea el estándar.

## Formatos
- Agentes: subagentes de Claude Code (`.claude/agents/*.md`), con `skills:` para precargar su método.
- Skills: formato Agent Skills (`.claude/skills/<nombre>/SKILL.md`).
- Comandos: `.claude/commands/*.md`.

## Límites conocidos
- No se ha medido en negocios reales cuánto tiempo ahorra ni qué resultados da.
- Los datos de la pastelería son inventados.
- Los tiempos de `docs/FLUJOS.md` son estimaciones.
