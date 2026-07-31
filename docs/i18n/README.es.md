# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Idiomas:**
[English](../../README.md) ·
[中文](README.zh.md) ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
[العربية](README.ar.md) ·
[Русский](README.ru.md) ·
[Deutsch](README.de.md) ·
[Français](README.fr.md) ·
**Español** ·
[Italiano](README.it.md) ·
[Português](README.pt.md) ·
[Nederlands](README.nl.md) ·
[Polski](README.pl.md) ·
[Čeština](README.cs.md) ·
[Slovenčina](README.sk.md) ·
[Slovenščina](README.sl.md) ·
[Magyar](README.hu.md) ·
[Română](README.ro.md) ·
[Български](README.bg.md) ·
[Hrvatski](README.hr.md) ·
[Ελληνικά](README.el.md) ·
[Dansk](README.da.md) ·
[Svenska](README.sv.md) ·
[Suomi](README.fi.md) ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[todas las traducciones](README.md)

---

Habilidades de agente que convierten la **memoria del proyecto en habilidades curadas de carga automática** — y evitan que esas habilidades se pudran.

La mayoría de los sistemas de memoria solo **acumulan**. Recuerdan todo: callejones sin salida, parches temporales, conclusiones obsoletas. Este paquete cierra el ciclo con dos habilidades complementarias:

| Habilidad | Rol |
|-----------|-----|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memoria → `SKILL.md` verificado + libro de procedencia |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Deriva / solapamiento / hinchazón → **KEEP · REFRESH · MERGE · PRUNE** |

Funciona con cualquier host compatible con [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot y similares. Instálalo una vez con [`npx skills`](https://github.com/vercel-labs/skills); descúbrelo en [skills.sh](https://skills.sh).

## Por qué existe

Los agentes de código son más fuertes cuando reutilizan lo que aprendieron **en tu repositorio**. La memoria de sesión (mem0, claude-mem, notas) es buena para acumular — pero la memoria cruda es un mal disparador de carga automática:

- Mezcla hechos duraderos con depuración puntual
- Se queda obsoleta cuando el código se mueve
- No enseña al agente *cuándo* cargar el conocimiento

**Agent Skills** resuelve el descubrimiento y la carga progresiva. **Learn on the Job** es el puente que faltaba: cristalizar patrones verificados en habilidades y auditarlas para que mapas caducados no envenenen la siguiente tarea.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Para quién

- Equipos que ejecutan agentes de código **a diario** en repositorios de larga vida
- Quien ya tiene memoria de proyecto pero nunca la convierte en habilidades reutilizables
- Mantenedores que quieren habilidades que **apunten a archivos vivos**, no copias estilo wiki que se desvían
- Quien publica habilidades en setups multiagente (`.agents/skills` / `.claude/skills`)

## Características

- **Bucle de dos habilidades** — aprender (`distill-skill`) y olvidar lo incorrecto (`skill-audit`)
- **Verificación contra archivos vivos** — cada afirmación estructural se comprueba contra el árbol actual
- **Libro de procedencia** — señal barata de deriva (`source_of_truth` + `last_verified_git`)
- **Memoria independiente del backend** — mem0, claude-mem o notas simples; se detiene de forma limpia si no hay nada
- **Portable** — sin IDs de herramientas ligadas a un host; funciona entre clientes Agent Skills
- **Seguro por defecto** — la auditoría es solo informe salvo con `--fix`; sin borrados silenciosos
- **Rechazo duro de ubicación incorrecta** — preferir código/config/tests a inventar una habilidad
- **Divulgación progresiva** — cuerpos `SKILL.md` delgados; detalle en `references/`

## Instalación

### Recomendado

```bash
npx skills add alexio777/learn-on-the-job
```

### Solo habilidades concretas

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Instalación global (todos los proyectos)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Apuntar a agentes concretos

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Listar el contenido del paquete (sin instalar)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Uso puntual sin instalar

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Desde un checkout local

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Actualizar más tarde

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Requisitos previos

| Requisito | Por qué |
|-----------|---------|
| **Repositorio Git** | El libro guarda SHA cortos; la deriva usa `git log` |
| **Memoria de proyecto** | Algo que distill pueda leer (ver abajo) |
| **Host Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backends de memoria (gana el primero disponible)

1. **mem0** (o MCP/API similar de memoria de proyecto) — filtrar a este repositorio
2. **claude-mem** / almacén local de observaciones
3. **Notas en el sistema de archivos** — `MEMORY.md`, `docs/memory/`, transcripciones de sesión que indiques

Si nada produce memorias con alcance de proyecto, `distill-skill` **se detiene de forma limpia** e informa qué buscó. Nunca inventa memorias.

## Inicio rápido

1. Trabaja en un repositorio unas cuantas sesiones con la memoria activa (o pega notas de sesión).
2. Pide al agente que ejecute **distill-skill**:

   > Destila una habilidad sobre cómo desplegamos esta aplicación.

   O modo por lotes (sin tema):

   > Ejecuta distill-skill en modo por lotes para cada clúster denso de memoria.

3. Revisa el `.agents/skills/<name>/SKILL.md` propuesto y la entrada del libro. Haz commit cuando estés contento.
4. Tras más trabajo, ejecuta **skill-audit**:

   > Audita las habilidades del repositorio en busca de podredumbre.

5. Solo lint mecánico:

   > skill-audit --fix

6. Para refrescar contenido, ejecuta los seguimientos impresos:

   > distill-skill deploy-wrangler

## Cómo funciona el bucle

```text
  session work
       │
       ▼
  memory store  ──distill-skill──►  .agents/skills/<name>/SKILL.md
       │                                    │
       │                                    ├── distill-skill-ledger.json
       │                                    │     (source_of_truth + sha)
       │                                    ▼
       └────────────── skill-audit ◄── drift / overlap / bloat
                              │
                    KEEP / REFRESH / MERGE / PRUNE
                              │
                    REFRESH ──► distill-skill again
```

### Reglas duras (ambas habilidades)

1. **La memoria es cruda; las habilidades están curadas.** Nunca vuelques la memoria literalmente.
2. **Verifica contra archivos vivos.** Las afirmaciones no verificadas se convierten en matices, no en aserciones.
3. **La auditoría detecta; distill re-verifica.** La auditoría no reescribe cuerpos de habilidades en silencio.
4. **Rechazo duro de ubicación incorrecta.** Preferir código/config/tests a inventar una habilidad.
5. **Puerta de revisión humana.** No hagas commit silencioso de habilidades destiladas.

## Referencia de habilidades

### distill-skill

**Cuándo usarlo:** cristalizar memoria en habilidades de carga automática; pase learn-on-the-job; convertir patrones repetidos en `SKILL.md`.

| Modo | Entrada | Comportamiento |
|------|---------|----------------|
| Único | Tema o nombre de habilidad | Destilar una habilidad |
| Lote | Tema vacío | Cada clúster denso (tope: planificar primero si >5 habilidades) |

**Pipeline:** localizar memoria → agrupar → deduplicar/etiquetar (NEW/UPDATE/SKIP/PRUNE) → extraer y marcar → verificar en vivo → escribir → libro → puerta keep-iff-improves → informe.

**Etiquetas:**

| Etiqueta | Acción |
|----------|--------|
| NEW | Crear `SKILL.md` |
| UPDATE | Reescritura compacta (nunca append / nunca «Recent updates») |
| SKIP | Dejar intacto |
| PRUNE | Proponer borrado (sin `rm` silencioso) |

**Escribe:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Si el repositorio ya usa `.claude/skills/`, se usa ese árbol y la ruta de libro correspondiente. **Un árbol por repositorio — sin doble escritura.**

Detalles: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) y sus `references/`.

### skill-audit

**Cuándo usarlo:** auditar / refrescar / podar habilidades; comprobar podredumbre; clasificar KEEP/REFRESH/MERGE/PRUNE.

| Flag | Significado |
|------|-------------|
| `--report-only` | Nunca escribe (predeterminado en ejecuciones multi-habilidad) |
| `--fix` | Solo lint mecánico + ajuste de descripciones + PRUNE confirmados |
| `--changed-since <ref>` | Solo habilidades cuyas fuentes cambiaron desde `<ref>` |

**Etiquetas primarias:**

| Etiqueta | Significado | Reescritura de contenido |
|----------|-------------|--------------------------|
| KEEP | Fuentes limpias, disparador nítido | — |
| REFRESH | Deriva o afirmaciones obsoletas | Ejecutar `distill-skill <name>` |
| MERGE | Solapamiento en las mismas fuentes | El usuario elige el dueño |
| PRUNE | El sujeto desapareció | Confirmar borrado + quitar del libro |

**Flags secundarios** (nunca sustituyen la etiqueta primaria): `prime?`, `untested-gate?`, flags de uso opcionales `never-loaded` / `hot-but-flagged`.

Detalles: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Libro de procedencia

Archivo satélite (nunca bajo `skills/`, para que no se cargue automáticamente):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Campo | Propósito |
|-------|-----------|
| `source_of_truth` | Archivos vivos que mapea la habilidad — señal barata de deriva |
| `last_verified_git` | SHA corto cuando se confirmaron las afirmaciones por última vez |
| `source_memory_ids` | Procedencia de vuelta a la memoria |
| `behavior_tested` | Resultado RED/GREEN opcional para habilidades de disciplina |

Esquema completo: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Ejemplo: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Cómo se ve una buena habilidad destilada

- **Description** = disparador preciso de carga automática (tareas, archivos, verbos) — no un volcado de flujo de trabajo
- **Cuerpo** = mapa + pasos + trampas; preferir enlaces a archivos vivos sobre contenido copiado
- **Presupuesto de líneas** = objetivo 40–90 líneas; avisar pasadas 120; dividir pasadas ~160
- **Mapa vs disciplina** = los mapas de hechos necesitan verificación en vivo; las reglas de puerta pueden usar RED/GREEN opcional

Plantilla: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Ejemplo: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Estructura del paquete

```text
skills/
  distill-skill/
    SKILL.md
    assets/skill-template.md
    references/
      memory-backends.md
      skill-shape.md
      ledger-schema.md
      behavioral-gate.md
  skill-audit/
    SKILL.md
    references/
      labels.md
      report-format.md
examples/
  sample-ledger.json
  sample-skill/SKILL.md
docs/i18n/
  README.<lang>.md          # translations of this document
```

## Compatibilidad de hosts

| Ejemplos de host | Ruta típica de habilidades del proyecto |
|------------------|------------------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Habilidades de usuario globales | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` instala en los agentes que selecciones. Distill **escribe** habilidades locales al proyecto para que se puedan commitear y compartir con el equipo.

## Seguridad y privacidad

- **No destructivo por defecto** — skill-audit es solo informe salvo con `--fix`
- **Nunca edita habilidades globales del usuario** — solo informa solapamiento
- **Nunca borra directorios de habilidades sin confirmación**
- **Sin commits silenciosos** — puerta de revisión humana sobre la salida de distill
- **La memoria sigue siendo tuya** — este paquete solo aporta instrucciones; no llama a casa
- **RED/GREEN de comportamiento** es opcional si el host no tiene subagentes (flag `untested-gate?`)

No pongas secretos en habilidades destiladas. Prefiere punteros a *nombres* de variables de entorno, no valores.

## Preguntas frecuentes

**¿Necesito mem0?**  
No. Cualquier superficie de memoria funciona, incluidas notas pegadas. Sin fuente de memoria, distill se detiene con un mensaje claro.

**¿Sobrescribirá mis habilidades existentes?**  
Solo las que selecciones para UPDATE durante distill. La auditoría nunca reescribe cuerpos; REFRESH siempre vuelve a distill.

**¿Dónde deben vivir las habilidades?**  
Prefiere `.agents/skills/` en repositorios multiagente. Mantén coherencia con el árbol que ya usa tu equipo.

**¿Por qué una habilidad caducada es peor que ninguna?**  
La carga automática inyecta un mapa incorrecto en el contexto del agente en tareas coincidentes. skill-audit existe para atrapar eso.

**¿Puedo usar solo una de las dos habilidades?**  
Sí, pero el bucle es más débil. Distill sin auditoría acumula podredumbre; auditoría sin distill no tiene contenido de calidad que mantener.

**¿Está afiliado a Anthropic / Vercel / OpenAI?**  
No. Sigue el formato abierto [Agent Skills](https://agentskills.io) e instala vía el CLI comunitario `npx skills`.

## Desarrollo

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Notas para contribuidores: [AGENTS.md](../../AGENTS.md). Registro de cambios: [CHANGELOG.md](../../CHANGELOG.md).

### Pautas de edición

1. Mantén cada `skills/*/SKILL.md` delgado; pon la profundidad en `references/`.
2. Las descriptions son **solo disparadores** — sin volcados de flujo en el frontmatter.
3. Mantén portabilidad: sin IDs de herramientas del host, sin rutas home absolutas.
4. `name` en el frontmatter debe coincidir con el nombre del directorio padre.
5. Sube `metadata.version` y `CHANGELOG.md` en cambios visibles al usuario.
6. Las demos viven bajo `examples/`, nunca bajo `skills/` (o se instalan).

### Actualizar traducciones

El inglés (`README.md`) es la fuente de verdad. Las traducciones viven en `docs/i18n/README.<lang>.md`. Cuando cambies documentación de usuario, actualiza primero el inglés y luego refresca las traducciones.

## Licencia

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Relacionado

- [Especificación Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — descubrir e instalar habilidades
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Este paquete en GitHub](https://github.com/alexio777/learn-on-the-job)
