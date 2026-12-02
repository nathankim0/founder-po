<p align="center">
  <img src="assets/banner.png" alt="founder-po banner" width="100%">
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.ko.md">한국어</a> · <a href="README.zh.md">中文</a> · <b>Español</b>
</p>

# founder-po

**Un agente que decide qué debe construir tu app a continuación, y por qué, como lo haría un fundador de startup con experiencia.**

## Qué es

founder-po es una skill de agente para decisiones de producto. Pregúntale "¿qué hacemos ahora?" o ejecútala cada mañana. Determina en qué etapa de crecimiento está el producto y encuentra el cuello de botella más grande. Después elige de una a tres apuestas y escribe especificaciones de tareas que otros agentes o personas pueden ejecutar sin contexto adicional. Cuando vuelven los resultados, los evalúa solo con evidencia.

No escribe código ni gestiona agentes. Solo toma decisiones de producto, escribe las especificaciones y evalúa los resultados, así que puedes combinarla con cualquier orquestador o agente de programación.

## Por qué existe

Idear, revisar métricas, pensar en experimentos virales y decidir qué construir suele recaer en una sola persona que empieza de cero cada día. Los prompts genéricos de PM dan consejos genéricos, y los agentes que corren mucho tiempo inflan su memoria hasta que las suposiciones viejas parecen hechos.

founder-po lo resuelve de tres maneras:

- **Conocimiento concreto.** Sus reglas salen de 99 charlas públicas de los equipos de producto de Toss y Daangn, dos grandes apps de consumo de Corea, y cada regla cita el minuto exacto del video original.
- **Conflictos resueltos por condición.** Cuando las charlas se contradicen, no elige un lado. Convierte cada desacuerdo en una regla que dice qué lado aplica y cuándo: 31 reglas en `references/conflicts.md`.
- **Una memoria que se mantiene pequeña.** Reescribe su estado en cada ejecución en lugar de acumularlo, así que lo que lee se mantiene casi igual sin importar cuántos días lleve funcionando.

## Qué hace

| Modo | Cuándo | Qué pasa |
|---|---|---|
| Qué sigue | "¿qué hacemos ahora?", "¿por qué no crecemos?", una ejecución programada cada mañana | diagnóstico de etapa, cuello de botella, más de 10 ideas, apuestas puntuadas, verificaciones de solo lectura ejecutadas al momento, una recomendación, especificaciones solo para cambios de producto |
| Revisión | vuelven los resultados de una tarea entregada | aceptar, pedir cambios o descartar, solo con la evidencia recibida |
| Ideación | "dame ideas para X" | ideas extraídas de rastros de comportamiento, puntos de abandono y mecánicas ya probadas |
| Métricas | "revisa nuestros números" | meseta de retención, Carrying Capacity (nuevos usuarios diarios ÷ tasa de abandono diaria), momento "ajá", activación, desglose de entradas |
| Desde cero | un producto nuevo antes del ajuste producto-mercado | la prueba más barata de una hipótesis central (landing falsa, MVP manual) |

La ejecución de la mañana hace primero la revisión y luego "qué sigue". La skill guarda estos archivos en una carpeta `.po/` de tu proyecto:

- `product.md`: qué es el producto y de dónde salen sus datos
- `now.md`: el cuello de botella actual y las apuestas activas, reescrito en cada ejecución
- `learnings.md`: como máximo 30 entradas, cada una marcada como hecho, hipótesis o decisión
- un registro diario breve y un archivo de especificación por tarea

`scripts/po_lint.py` comprueba los límites de tamaño y las entradas desactualizadas.

## Ejemplo

Esta es una primera ejecución real de la mañana sobre la [app de Bluesky](https://github.com/bluesky-social/social-app), de código abierto, sin acceso a sus analíticas. La skill escribe en coreano; este fragmento del `.po/now.md` que creó está traducido:

```text
## Etapa y cuello de botella
- Etapa: desconocida. No se ve la retención por cohortes
- Cuello de botella: medición. No hay datos de retención, entradas ni embudo;
  los eventos de la app solo van a un servidor privado (consultado el 2026-12-02)

## Apuestas activas
- B1: Construir una retención semanal por cohortes (cota inferior) con datos públicos del protocolo. Se evalúa el 2026-12-05
- B2: Comprobar si los follows de las primeras 24 horas (la pista "follow 10" de la propia app)
      predicen la actividad en la semana 4. Después de B1. Se evalúa el 2026-12-09
- B3: Revisar los eventos que faltan en el embudo registro → primera experiencia feliz. Se evalúa el 2026-12-04

## Requiere una decisión humana
- Acceso de lectura a las analíticas internas. Recomendación: pedir un solo
  panel de retención y embudo de solo lectura
```

La skill se negó a inventar ideas de funcionalidades sin números. Encontró en el código la suposición de la propia app sobre su momento "ajá" (`follow-10`), la convirtió en una especificación verificable y señaló la decisión que solo una persona podía tomar. La prueba también mostró huecos, como no tener camino cuando la única fuente de datos es pedir un permiso, y se corrigieron antes de publicar.

## Requisitos

- Un agente que cargue skills (Claude Code, Codex o cualquier herramienta que lea `SKILL.md`)
- Python 3 para `scripts/po_lint.py` (solo biblioteca estándar)

## Instalación

Como plugin de Claude Code:

```bash
claude plugin marketplace add nathankim0/founder-po
claude plugin install founder-po@founder-po
```

En cualquier agente, copiando la carpeta de la skill:

```bash
git clone https://github.com/nathankim0/founder-po.git
cp -R founder-po/skills/founder-po ~/.claude/skills/   # o la carpeta de skills de tu agente
```

## Uso

En el repositorio de tu app, pide en lenguaje normal, por ejemplo "what should we do next?" o "오늘 할 일 정해" ("decide qué hacemos hoy"). La primera ejecución crea `.po/` y rellena `product.md` a partir del repositorio. Anota dónde viven tus métricas en su sección de "fuentes de datos", para que cada ejecución consulte números frescos en lugar de fiarse de la memoria.

Para una ejecución diaria, programa tu agente para que envíe la misma petición cada mañana. Con Claude Code, por ejemplo (ilustrativo):

```bash
cd /path/to/your-app && claude -p "오늘 할 일 정해"
```

Las especificaciones de tareas quedan en `.po/handoff/`. Pásalas a tu agente de programación o a tu orquestador. Quien ejecuta rellena la sección de "resultado" y cambia el estado a "resultado recibido", y la siguiente ejecución lo evalúa.

## Estructura del repositorio

```text
skills/founder-po/SKILL.md            cuerpo siempre cargado: postura, 12 principios, modos, tabla de etapas
skills/founder-po/references/         guías cargadas bajo demanda, una sección cada vez
  conflicts.md                        31 reglas por condición donde las fuentes se contradicen
  operating-loop.md                   la ejecución de la mañana paso a paso
  roles.md                            roles de generador, juez, crítico e investigador de mercado en contextos separados
  memory.md                           límites, limpieza y reglas contra la contaminación de .po/
  sources.md                          las 99 charlas de origen
skills/founder-po/templates/          archivos de .po/ y formato de especificación de tareas
skills/founder-po/scripts/po_lint.py  comprobación de tamaño y frescura
tests/                                pruebas del lint y pares de ideas etiquetados para evaluar al juez
```

## Créditos

El conocimiento viene de 99 charlas públicas de Toss y Daangn. El diseño de la memoria y de la entrega de tareas toma ideas de pm-brain, Symphony, metaswarm, codeden, paperclip y pm-skills. Consulta [ATTRIBUTIONS.md](ATTRIBUTIONS.md). Este proyecto no está afiliado a Toss ni a Daangn.

## Licencia

MIT
