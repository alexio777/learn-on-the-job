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
[Español](README.es.md) ·
[Italiano](README.it.md) ·
**Português** ·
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
[todas as traduções](README.md)

---

Skills de agente que transformam a **memória do projeto em skills curadas de carregamento automático** — e impedem que essas skills apodreçam.

A maioria dos sistemas de memória só **acumula**. Lembram de tudo: becos sem saída, gambiarras temporárias, conclusões desatualizadas. Este pacote fecha o ciclo com duas skills complementares:

| Skill | Função |
|-------|--------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memória → `SKILL.md` verificado + ledger de proveniência |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Deriva / sobreposição / inchaço → **KEEP · REFRESH · MERGE · PRUNE** |

Funciona com qualquer host compatível com [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot e similares. Instale uma vez via [`npx skills`](https://github.com/vercel-labs/skills); descubra em [skills.sh](https://skills.sh).

## Por que existe

Agentes de código ficam mais fortes quando reutilizam o que aprenderam **no seu repositório**. Memória de sessão (mem0, claude-mem, notas) é ótima para acumular — mas memória bruta é um gatilho ruim de carregamento automático:

- Mistura fatos duradouros com depuração pontual
- Fica obsoleta quando o código se move
- Não ensina ao agente *quando* carregar o conhecimento

**Agent Skills** resolve descoberta e carregamento progressivo. **Learn on the Job** é a ponte que faltava: cristalizar padrões verificados em skills e auditá-los para que mapas envelhecidos não envenenem a próxima tarefa.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Para quem

- Equipes que rodam agentes de código **diariamente** em repositórios de longa vida
- Quem já tem memória de projeto mas nunca a transforma em skills reutilizáveis
- Mantenedores que querem skills que **apontem para arquivos vivos**, não copiar-e-colar estilo wiki que deriva
- Quem entrega skills em setups multiagente (`.agents/skills` / `.claude/skills`)

## Funcionalidades

- **Ciclo de duas skills** — aprender (`distill-skill`) e esquecer o que está errado (`skill-audit`)
- **Verificação em arquivos vivos** — cada afirmação estruturante é checada contra a árvore atual
- **Ledger de proveniência** — sinal barato de deriva (`source_of_truth` + `last_verified_git`)
- **Memória independente de backend** — mem0, claude-mem ou notas simples; para de forma limpa se não houver nada
- **Portátil** — sem IDs de ferramentas ligadas a um host; funciona entre clientes Agent Skills
- **Seguro por padrão** — a auditoria é só relatório salvo com `--fix`; sem exclusões silenciosas
- **Recusa rígida de colocação errada** — preferir código/config/testes a fabricar uma skill
- **Divulgação progressiva** — corpos `SKILL.md` enxutos; detalhe em `references/`

## Instalação

### Recomendado

```bash
npx skills add alexio777/learn-on-the-job
```

### Apenas skills específicas

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Instalação global (todos os projetos)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Mirar agentes específicos

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Listar o conteúdo do pacote (sem instalar)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Uso pontual sem instalar

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### A partir de um checkout local

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Atualizar depois

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Pré-requisitos

| Requisito | Por quê |
|-----------|---------|
| **Repositório Git** | O ledger guarda SHAs curtos; a deriva usa `git log` |
| **Memória de projeto** | Algo que o distill possa ler (veja abaixo) |
| **Host Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backends de memória (o primeiro disponível vence)

1. **mem0** (ou MCP/API semelhante de memória de projeto) — filtrar para este repositório
2. **claude-mem** / armazenamento local de observações
3. **Notas no sistema de arquivos** — `MEMORY.md`, `docs/memory/`, transcrições de sessão que você indicar

Se nada produzir memórias no escopo do projeto, `distill-skill` **para de forma limpa** e informa o que procurou. Nunca inventa memórias.

## Início rápido

1. Trabalhe num repositório por algumas sessões com a memória ligada (ou cole notas de sessão).
2. Peça ao agente para executar **distill-skill**:

   > Destile uma skill sobre como fazemos o deploy deste app.

   Ou modo em lote (sem tópico):

   > Execute distill-skill em modo lote para cada cluster denso de memória.

3. Revise o `.agents/skills/<name>/SKILL.md` proposto e a entrada do ledger. Faça commit quando estiver satisfeito.
4. Após mais trabalho, execute **skill-audit**:

   > Audite as skills do repositório em busca de apodrecimento.

5. Apenas lint mecânico:

   > skill-audit --fix

6. Para atualizar o conteúdo, execute os follow-ups impressos:

   > distill-skill deploy-wrangler

## Como o ciclo funciona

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

### Regras rígidas (ambas as skills)

1. **Memória é bruta; skills são curadas.** Nunca despeje a memória literalmente.
2. **Verifique contra arquivos vivos.** Afirmações não verificadas viram ressalvas, não asserções.
3. **A auditoria detecta; distill re-verifica.** A auditoria não reescreve corpos de skills em silêncio.
4. **Recusa rígida de colocação errada.** Preferir código/config/testes a fabricar uma skill.
5. **Portão de revisão humana.** Não faça commit silencioso de skills destiladas.

## Referência de skills

### distill-skill

**Quando usar:** cristalizar memória em skills de carregamento automático; passagem learn-on-the-job; transformar padrões repetidos em `SKILL.md`.

| Modo | Entrada | Comportamento |
|------|---------|---------------|
| Único | Tópico ou nome da skill | Destilar uma skill |
| Lote | Tópico vazio | Cada cluster denso (teto: planejar primeiro se >5 skills) |

**Pipeline:** localizar memória → agrupar → deduplicar/rotular (NEW/UPDATE/SKIP/PRUNE) → extrair e marcar → verificar ao vivo → escrever → ledger → portão keep-iff-improves → relatório.

**Rótulos:**

| Rótulo | Ação |
|--------|------|
| NEW | Criar `SKILL.md` |
| UPDATE | Reescrita compacta (nunca append / nunca «Recent updates») |
| SKIP | Deixar intacto |
| PRUNE | Propor exclusão (sem `rm` silencioso) |

**Escreve:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Se o repositório já usa `.claude/skills/`, essa árvore e o caminho de ledger correspondente são usados. **Uma árvore por repositório — sem escrita dupla.**

Detalhes: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) e suas `references/`.

### skill-audit

**Quando usar:** auditar / atualizar / podar skills; verificar apodrecimento; classificar KEEP/REFRESH/MERGE/PRUNE.

| Flag | Significado |
|------|-------------|
| `--report-only` | Nunca escreve (padrão em execuções multi-skill) |
| `--fix` | Apenas lint mecânico + ajuste de descriptions + PRUNEs confirmados |
| `--changed-since <ref>` | Apenas skills cujas fontes mudaram desde `<ref>` |

**Rótulos primários:**

| Rótulo | Significado | Reescrita de conteúdo |
|--------|-------------|------------------------|
| KEEP | Fontes limpas, gatilho nítido | — |
| REFRESH | Deriva ou afirmações envelhecidas | Executar `distill-skill <name>` |
| MERGE | Sobreposição nas mesmas fontes | O usuário escolhe o dono |
| PRUNE | Assunto sumiu | Confirmar exclusão + remoção do ledger |

**Flags laterais** (nunca substituem o rótulo primário): `prime?`, `untested-gate?`, flags de uso opcionais `never-loaded` / `hot-but-flagged`.

Detalhes: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Ledger de proveniência

Arquivo sidecar (nunca sob `skills/`, para nunca carregar automaticamente):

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
| `source_of_truth` | Arquivos vivos que a skill mapeia — sinal barato de deriva |
| `last_verified_git` | SHA curto quando as afirmações foram confirmadas pela última vez |
| `source_memory_ids` | Proveniência de volta à memória |
| `behavior_tested` | Resultado RED/GREEN opcional para skills de disciplina |

Esquema completo: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Exemplo: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Como é uma boa skill destilada

- **Description** = gatilho preciso de carregamento automático (tarefas, arquivos, verbos) — não um dump de fluxo de trabalho
- **Corpo** = mapa + passos + armadilhas; preferir links para arquivos vivos a conteúdo copiado
- **Orçamento de linhas** = alvo 40–90 linhas; avisar após 120; dividir após ~160
- **Mapa vs disciplina** = mapas de fatos precisam de verificação ao vivo; regras de portão podem usar RED/GREEN opcional

Modelo: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Exemplo: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Estrutura do pacote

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

## Compatibilidade de hosts

| Exemplos de host | Caminho típico de skills do projeto |
|------------------|--------------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Skills de usuário globais | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` instala nos agentes que você selecionar. Distill **escreve** skills locais ao projeto para que possam ser commitadas e compartilhadas com a equipe.

## Segurança e privacidade

- **Não destrutivo por padrão** — skill-audit é só relatório salvo com `--fix`
- **Nunca edita skills globais do usuário** — apenas reporta sobreposição
- **Nunca apaga diretórios de skills sem confirmação**
- **Sem commits silenciosos** — portão de revisão humana na saída do distill
- **A memória continua sua** — este pacote só entrega instruções; não liga para casa
- **RED/GREEN comportamental** é opcional se o host não tiver subagentes (flag `untested-gate?`)

Não coloque segredos em skills destiladas. Prefira ponteiros para *nomes* de variáveis de ambiente, não valores.

## Perguntas frequentes

**Preciso de mem0?**  
Não. Qualquer superfície de memória funciona, inclusive notas coladas. Sem fonte de memória, distill para com uma mensagem clara.

**Isso vai sobrescrever minhas skills existentes?**  
Só as skills que você selecionar para UPDATE durante o distill. A auditoria nunca reescreve corpos; REFRESH sempre volta ao distill.

**Onde as skills devem ficar?**  
Prefira `.agents/skills/` para repositórios multiagente. Mantenha consistência com a árvore que sua equipe já usa.

**Por que uma skill envelhecida é pior do que nenhuma?**  
O carregamento automático injeta um mapa errado no contexto do agente em tarefas correspondentes. skill-audit existe para pegar isso.

**Posso usar só uma das duas skills?**  
Sim, mas o ciclo fica mais fraco. Distill sem auditoria acumula apodrecimento; auditoria sem distill não tem conteúdo de qualidade para manter.

**Isto é afiliado à Anthropic / Vercel / OpenAI?**  
Não. Segue o formato aberto [Agent Skills](https://agentskills.io) e instala via o CLI comunitário `npx skills`.

## Desenvolvimento

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Notas de contribuidores: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Diretrizes de edição

1. Mantenha cada `skills/*/SKILL.md` enxuto; coloque profundidade em `references/`.
2. Descriptions são **apenas gatilhos** — sem dumps de fluxo no frontmatter.
3. Mantenha portabilidade: sem IDs de ferramentas do host, sem caminhos home absolutos.
4. `name` no frontmatter deve ser igual ao nome do diretório pai.
5. Atualize `metadata.version` e `CHANGELOG.md` em mudanças visíveis ao usuário.
6. Demos ficam em `examples/`, nunca em `skills/` (senão são instaladas).

### Atualizar traduções

O inglês (`README.md`) é a fonte da verdade. As traduções ficam em `docs/i18n/README.<lang>.md`. Ao mudar documentação voltada ao usuário, atualize primeiro o inglês e depois refresque as traduções.

## Licença

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Relacionado

- [Especificação Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — descobrir e instalar skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Este pacote no GitHub](https://github.com/alexio777/learn-on-the-job)
