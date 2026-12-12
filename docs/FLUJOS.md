# Los 7 flujos del sistema

Cada flujo dice quién trabaja, en qué orden y dónde se detiene para esperar a una persona. Los rombos son decisiones; los recuadros rojos son **altos para humano**.

## 1. El ciclo semanal

```mermaid
flowchart TD
    A["Lunes: /semana"] --> B["Investigación<br/>tendencias · audiencia · palabras clave"]
    B --> C["Plan de la semana<br/>calendario editorial"]
    C --> D{"¿El dueño está de<br/>acuerdo con el plan?"}
    D -- "No" --> C
    D -- "Sí" --> E["Contenido<br/>posts y correos"]
    E --> F["Estudio creativo<br/>video · diseño · voz · edición"]
    F --> G["Mesa de aprobación<br/>6 compuertas de calidad"]
    G -- "Falla" --> E
    G -- "Pasa" --> H["ALTO: /aprobar<br/>decide el dueño"]:::alto
    H -- "Con cambios" --> E
    H -- "Aprobado" --> I["Programador y publicadores"]
    I --> J["Todos los días: /dia<br/>comentarios · leads · citas"]
    J --> K["Viernes: /cierre-semanal<br/>5 analistas"]
    K --> L["Encargo de la próxima semana"]
    L --> A
    classDef alto fill:#FFE3E0,stroke:#FF2D2D,stroke-width:2px,color:#0B1F44
```

## 2. La vida de una pieza

```mermaid
stateDiagram-v2
    [*] --> Idea
    Idea --> Borrador: redactor
    Borrador --> EnRevision: mesa de aprobación
    EnRevision --> Borrador: falla una compuerta
    EnRevision --> EnAprobacion: pasa las 6
    EnAprobacion --> Aprobado: el dueño dice sí
    EnAprobacion --> ConCambios: el dueño pide cambios
    EnAprobacion --> Descartado: el dueño dice no
    ConCambios --> Borrador
    Aprobado --> Programada: programador
    Programada --> Publicada: publicador o persona
    Publicada --> Medida: analista
    Medida --> [*]
    Descartado --> [*]
```

Solo una persona mueve una pieza de «En aprobación» a «Aprobado».

## 3. De un comentario a una respuesta

```mermaid
flowchart TD
    A["Comentario, mensaje o reseña"] --> B["comentarios-y-dm<br/>clasifica"]
    B --> C{"¿Qué tipo es?"}
    C -- "Pregunta u objeción" --> D["Respuesta con datos<br/>de conocimiento/"]
    C -- "Elogio" --> E["Agradecimiento corto"]
    C -- "Lead" --> F["Respuesta + pregunta<br/>y pasa al flujo 4"]
    C -- "Queja o delicado" --> G["ALTO: escalamiento<br/>no se contesta solo"]:::alto
    C -- "Spam" --> H["No se contesta"]
    D --> I{"¿Este tipo puede<br/>salir solo?"}
    E --> I
    F --> I
    I -- "Sí, lo autoriza aprobacion.md" --> J["Se envía"]
    I -- "No" --> K["ALTO: borrador<br/>para el dueño"]:::alto
    classDef alto fill:#FFE3E0,stroke:#FF2D2D,stroke-width:2px,color:#0B1F44
```

## 4. De un lead a una venta

```mermaid
flowchart LR
    A["Lead detectado"] --> B["captador-de-leads<br/>registra con origen"]
    B --> C["calificador"]
    C --> D{"¿Qué tan cerca<br/>está de comprar?"}
    D -- "Caliente" --> E["ALTO: aviso al dueño"]:::alto
    D -- "Tibio" --> F["agendador-de-citas"]
    D -- "Frío" --> G["Vuelve al contenido"]
    E --> F
    F --> H["recordatorios<br/>1 día y 2 horas antes"]
    H --> I["Cita"]
    I --> J["link-de-pago<br/>prepara el mensaje"]
    J --> K["ALTO: el dueño genera<br/>el link y cobra"]:::alto
    K --> L["Venta registrada<br/>en ventas.csv"]
    I -- "No compró" --> M["secuencias<br/>después de la cita"]
    classDef alto fill:#FFE3E0,stroke:#FF2D2D,stroke-width:2px,color:#0B1F44
```

## 5. Palabra clave → mensaje → cita (el imán de leads)

```mermaid
sequenceDiagram
    participant P as Persona
    participant R as Red social
    participant S as Sistema
    participant D as Dueño
    P->>R: Ve el video y comenta PASTEL
    R->>S: Comentario nuevo
    S->>S: comentarios-y-dm lo clasifica como lead
    S->>D: Respuesta y mensaje listos (si no salen solos)
    D->>P: «Listo, te la mandé por mensaje»
    D->>P: Mensaje con el regalo + «¿Para qué fecha?»
    S->>S: captador registra el lead con su origen
    P->>D: «Para el 14, somos 80»
    S->>D: Aviso de lead caliente
    D->>P: Propone 2 horarios de cita
```

## 6. Pase a humano (qué interrumpe el ciclo)

```mermaid
flowchart TD
    A["Señal"] --> B{"¿Cuál?"}
    B --> C["Cliente pide a una persona"]
    B --> D["Comentario enojado"]
    B --> E["Dato riesgoso"]
    B --> F["Post viral"]
    B --> G["Lead caliente"]
    B --> H["Se acaban los créditos"]
    C --> I["escalamiento"]
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J["Aviso de 4 líneas:<br/>qué pasó · dónde · propuesta · decisión"]
    J --> K["ALTO: decide el dueño"]:::alto
    K --> L["Se anota en bitácora<br/>y el ciclo sigue"]
    classDef alto fill:#FFE3E0,stroke:#FF2D2D,stroke-width:2px,color:#0B1F44
```

## 7. El ciclo de análisis

```mermaid
flowchart LR
    A["metricas.csv"] --> B["analista-de-posts"]
    C["leads.csv"] --> D["rastreador-de-llamadas"]
    E["ventas.csv"] --> F["rastreador-de-ingresos"]
    A --> G["analista-de-correo"]
    B --> H["alimentador-del-ciclo"]
    D --> H
    F --> H
    G --> H
    H --> I["aprendizajes.md"]
    H --> J["Encargo: más de · menos de · prueba"]
    I --> K["redactores, el lunes"]
    J --> K
```

## Tu semana, en tiempo

| Cuándo | Comando | Tu tiempo |
|---|---|---|
| Lunes | `/semana` y luego `/aprobar` | 30 a 45 minutos |
| Todos los días | `/pagina-de-la-manana` y `/dia` | 10 a 15 minutos |
| Viernes | `/cierre-semanal` | 15 minutos |

Los tiempos son una estimación para un negocio pequeño con 4 o 5 publicaciones por semana; no se han medido en uso real.
