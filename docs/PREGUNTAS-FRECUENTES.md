# Preguntas frecuentes

**¿Necesito saber programar?**
No. Se usa escribiendo comandos como `/semana` y contestando preguntas.

**¿Es gratis?**
El repositorio sí (licencia MIT). Claude Code requiere un plan de pago de Claude. Las herramientas que conectes tienen sus propios costos.

**¿De verdad son 36 agentes?**
Sí: 35 archivos en `.claude/agents/`, cada uno con un solo trabajo, más Claude Code como orquestador (`CLAUDE.md`). No trabajan todos al mismo tiempo; el orquestador llama a los que hacen falta.

**¿Publica solo en mis redes?**
Por defecto, no. Te deja todo listo y tú lo subes. Puedes conectar herramientas después (`docs/CONECTAR-HERRAMIENTAS.md`), y aun así nada sale sin tu aprobación.

**¿Qué diferencia hay entre un agente, una skill y un comando?**
- **Agente:** quién hace el trabajo (el Redactor de posts).
- **Skill:** cómo se hace bien (el método para escribir ganchos).
- **Comando:** lo que tú escribes para arrancar un flujo (`/semana`).

**¿Puedo usar solo una parte?**
Sí. Las skills funcionan solas: pide «usa la skill ganchos para este tema». Y puedes empezar con dos áreas (`docs/PLAN-30-DIAS.md`).

**¿Sirve para mi giro?**
Si vendes a personas o empresas y publicas contenido, sí. Mira `docs/ADAPTAR-A-TU-GIRO.md`. En giros regulados (salud, finanzas, legal) úsalo solo con revisión profesional.

**¿Qué pasa con los datos de mis clientes?**
Se quedan en los archivos de tu carpeta (`registro/`). El sistema guarda lo mínimo y no debe guardar tarjetas, documentos ni datos de salud. Revisa la ley de protección de datos de tu país; no subas esa carpeta a un repositorio público.

**¿Y si inventa algo?**
Los agentes tienen la instrucción de usar solo lo que está en `conocimiento/` y marcar «PENDIENTE» lo que falte, y la mesa de aprobación revisa cada dato. Aun así puede equivocarse: por eso tú apruebas todo.

**¿Garantiza resultados?**
No. Ordena el trabajo y te ahorra tiempo; los resultados dependen de tu oferta, tu constancia y lo que aprendas cada viernes.

**¿Funciona con otros agentes de código además de Claude Code?**
Las skills siguen el formato abierto de Agent Skills (carpeta con `SKILL.md`), así que otras herramientas que lo soporten pueden leerlas. Los agentes y comandos están hechos para Claude Code y no se han probado en otras.

**¿Cómo lo actualizo?**
Descarga la versión nueva y copia encima todo **menos** `conocimiento/`, `registro/` y `trabajo/`, que son tuyos.
