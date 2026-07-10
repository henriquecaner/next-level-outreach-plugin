<div align="center">

<a href="https://github.com/henriquecaner/next-level-outreach">
  <img src="../.github/assets/hero.png" alt="Next Level B2B Outreach — 40 Claude Code skills · briefing canônico · agent strategist" width="100%"/>
</a>

# Next Level B2B Outreach

**Plugin para Claude Code com 40 skills de outbound B2B + briefing canônico que persiste entre sessões.**

Slug: `nl-outreach` · Briefing da empresa preenchido uma vez, carregado em toda
sessão por um hook. Agent strategist para planos compostos. ZIPs prontos para
upload no Claude Cowork.

Tunado para **lemlist**, mas funciona igualmente bem com qualquer plataforma de cold email automatizado e LinkedIn DM personalizado (Outreach, Salesloft, Apollo, HeyReach, Smartlead, La Growth Machine e similares).

Com o MCP oficial do lemlist conectado, o Claude monta e ativa a cadência direto na ferramenta, não só escreve a copy. Veja [Orquestração via MCP](#orquestra%C3%A7%C3%A3o-via-mcp-lemlist).

[![Skills](https://img.shields.io/badge/skills-40-purple)](#cat%C3%A1logo-de-skills)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-compatible-D97757)](https://docs.claude.com/en/docs/claude-code)
[![Claude Cowork](https://img.shields.io/badge/Claude%20Cowork-ready-D97757)](#instala%C3%A7%C3%A3o)

[Quickstart](#quickstart-60-segundos) · [Download](#download) · [Skills](#cat%C3%A1logo-de-skills) · [MCP](#orquestra%C3%A7%C3%A3o-via-mcp-lemlist) · [Instalação](#instala%C3%A7%C3%A3o) · [Compatibilidade](#compatibilidade) · [Autor](#autor)

</div>

---

## O que é

Outbound B2B exige muito contexto repetido. A cada sessão com Claude você reexplica a mesma empresa: ICP, persona, value props, ofertas, competidores, dores. Tempo perdido, e inconsistência entre os artefatos que cada skill produz.

**Next Level B2B Outreach** resolve isso em dois pedaços. O command `/nl-outreach:onboard` invoca 8 skills em sequência (deep-company-analyser, value-prop-lister, offer-definer, icp-definer, persona-definer, competitor-finder, tam-sam-som-sizer, pain-identifier) e grava o resultado em `outreach-brief.md`. O hook `SessionStart` carrega esse briefing toda vez que você abre uma sessão. Claude já começa sabendo quem você é, quem atende, o que vende.

Você descreve a empresa uma vez. Depois disso, qualquer das 40 skills (copy de cold email, análise de pipeline, sequência de LinkedIn, debugging de n8n) já recebe o contexto pronto. Sem reperguntar.

---

## Por que isso importa

A maioria das skills de outbound vive isolada. Você abre uma para escrever cold email, fecha, abre outra para definir ICP, fecha. Cada uma pede o briefing do zero. Resultado: copy que não bate com a estratégia, ICP que muda de skill para skill, e você reconciliando tudo no meio.

`nl-outreach` trata o briefing como fonte única. O onboarding alimenta um arquivo só, e as outras skills leem dele. Mude algo no brief (nova value prop, persona ajustada, competidor novo) e todas as skills usam a versão atualizada na sessão seguinte. Não é orquestração mágica. É arquivo no disco que o hook injeta no contexto.

---

## Funciona com qualquer ferramenta de cold outreach

<div align="center">

[![lemlist](https://img.shields.io/badge/lemlist-FF4444?style=for-the-badge&logoColor=white)](https://lemlist.com)
[![Outreach](https://img.shields.io/badge/Outreach-1B70F0?style=for-the-badge&logoColor=white)](https://outreach.io)
[![Salesloft](https://img.shields.io/badge/Salesloft-005EFF?style=for-the-badge&logoColor=white)](https://salesloft.com)
[![Apollo](https://img.shields.io/badge/Apollo-1B2841?style=for-the-badge&logoColor=white)](https://apollo.io)
[![HeyReach](https://img.shields.io/badge/HeyReach-7C3AED?style=for-the-badge&logoColor=white)](https://heyreach.io)
[![Smartlead](https://img.shields.io/badge/Smartlead-00B879?style=for-the-badge&logoColor=white)](https://smartlead.ai)
[![Reply.io](https://img.shields.io/badge/Reply.io-F76D27?style=for-the-badge&logoColor=white)](https://reply.io)
[![Instantly](https://img.shields.io/badge/Instantly-9333EA?style=for-the-badge&logoColor=white)](https://instantly.ai)
[![Clay](https://img.shields.io/badge/Clay-EAB308?style=for-the-badge&logoColor=white)](https://clay.com)
[![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)](https://n8n.io)
[![Zapier](https://img.shields.io/badge/Zapier-FF4F00?style=for-the-badge&logo=zapier&logoColor=white)](https://zapier.com)
[![Make](https://img.shields.io/badge/Make-6D6AFF?style=for-the-badge&logoColor=white)](https://make.com)

</div>

O plugin foi escrito a partir da prática de outbound com **lemlist**. Várias skills referenciam o fluxo dessa ferramenta diretamente (filtros, signals, people database, integração via n8n e API). Para quem usa lemlist, o encaixe é menu por menu — vai funcionar muito bem.

A lógica de fundo das skills (priorização de ICP, definição de persona, sequência de mensagens, ângulos de copy, benchmarks de reply rate, scripts de cold call, handling de objeção) é independente de plataforma. Funciona com qualquer stack de cold outreach que suporte automação e personalização. Equivalentes diretos onde aplicar o plugin:

| Categoria | Ferramentas equivalentes |
|---|---|
| **Cold email** (sequência automatizada e personalizada) | lemlist, Outreach, Salesloft, Apollo, Reply.io, Smartlead, Instantly, Salesforge |
| **LinkedIn DM** (envio automatizado pós-conexão) | lemlist, HeyReach, La Growth Machine, Skylead, Dripify, Zopto |
| **Enrichment / prospecting** | lemlist, Apollo, Clay, Hunter, ZoomInfo, Dropcontact |
| **Workflow automation** | n8n, Zapier, Make, Workato |

Quando uma skill der um passo-a-passo com nome de menu específico de lemlist (ex: "Signals → Funding raised"), traduza para o equivalente da ferramenta que você usa. A lógica das skills (o "o quê" e o "porquê") não muda. Só o "onde clicar".

---

## Highlights

- **40 skills** cobrindo outbound, copywriting, ICP/persona, pesquisa de mercado, automação n8n e analytics
- **Tool-agnostic** — tunado para lemlist, mas funciona com qualquer ferramenta de cold email + LinkedIn DM (Outreach, Apollo, HeyReach, Smartlead, Salesloft, etc.)
- **Onboarding em 8 etapas** que materializa um briefing único (`outreach-brief.md`)
- **Hook `SessionStart`** carrega o brief automaticamente no começo de cada sessão
- **Agent `outreach-strategist`** age como Head of Growth virtual e coordena skills múltiplas
- **Command `/nl-outreach:onboard`** como ponto de entrada para setup inicial
- **Distribuição interna**: Claude Code CLI via `--plugin-dir plugin/` ou ZIP para Claude Cowork
- **40 ZIPs separados** para upload individual no Cowork (skill por skill)
- **Orquestração via MCP**: com o MCP oficial do lemlist conectado, o Claude constrói e ativa a campanha direto no lemlist (campanha, steps, condições, schedule e leads)

---

## Quickstart (60 segundos)

```bash
git clone https://github.com/henriquecaner/next-level-outreach.git
cd next-level-outreach
claude --plugin-dir plugin
```

Dentro da sessão:

```
/nl-outreach:onboard
```

O command pergunta onde salvar o brief, coleta o contexto da empresa (em massa ou guiado) e roda 8 skills em sequência. Ao final, você tem um `outreach-brief.md`. Da próxima sessão em diante, o hook `SessionStart` carrega ele automaticamente.

Para testar uma skill específica:

```
/nl-outreach:icp-definer
/nl-outreach:cold-call-script Head of Sales em SaaS Series A
/nl-outreach:copywriting-first-touch
```

### Demo do onboarding

<div align="center">
  <img src="../.github/assets/demo.svg" alt="Demo do /nl-outreach:onboard rodando 8 skills em sequência e gerando outreach-brief.md" width="100%"/>
</div>

---

## Download

Releases ficam em [GitHub Releases](https://github.com/henriquecaner/next-level-outreach/releases/latest). O repositório é privado, então o acesso exige permissão e `gh auth status` autenticado.

### v1.1.1 — release atual

| Asset | Tamanho | Para que serve |
|---|---|---|
| [`nl-outreach-1.1.1.zip`](https://github.com/henriquecaner/next-level-outreach/releases/download/v1.1.1/nl-outreach-1.1.1.zip) | ~180 KB | Plugin completo. Sobe como plugin organizacional no Claude Cowork |
| [`nl-outreach-1.1.1-skills-individual.zip`](https://github.com/henriquecaner/next-level-outreach/releases/download/v1.1.1/nl-outreach-1.1.1-skills-individual.zip) | ~169 KB | Bundle com 40 ZIPs separados. Sobe skill por skill em **Customize → Skills** |

A última release sempre fica em [releases/latest](https://github.com/henriquecaner/next-level-outreach/releases/latest).

---

## Como funciona

O fluxo padrão é: rodar `/nl-outreach:onboard` uma vez, deixar o brief pronto, depois invocar skills conforme a necessidade do dia. Quando você precisa de um plano composto (várias skills em ordem específica), aciona o agent `outreach-strategist`. Ele lê o brief, decide quais skills aplicar e em que sequência, e devolve um plano que você aprova ou ajusta antes de rodar.

```
/nl-outreach:onboard
   │
   ├─ deep-company-analyser
   ├─ value-prop-lister
   ├─ offer-definer
   ├─ icp-definer
   ├─ persona-definer        ───>  outreach-brief.md
   ├─ competitor-finder
   ├─ tam-sam-som-sizer
   └─ pain-identifier
                                          │
                                          ▼
                            hook SessionStart (toda sessão)
                                          │
                                          ▼
                  39 skills restantes + agent strategist
                  recebem o brief como contexto pronto
```

---

## Orquestração via MCP (lemlist)

As skills desenham a estratégia e escrevem a copy. Com o [MCP oficial do lemlist](https://developer.lemlist.com/mcp/setup) conectado ao Claude Code ou ao Cowork, o Claude vai além e constrói a cadência direto no lemlist: cria a campanha, os steps de email e LinkedIn, as condições do fluxo, o schedule e sobe os leads. Você para de copiar e colar no editor.

O fluxo vira design-to-deploy:

```
/nl-outreach:onboard            →  brief da empresa
outbound-campaign-architect     →  arquitetura da sequência
skills de copy                  →  mensagens por step
        │  (você aprova)
        ▼
MCP do lemlist                  →  campanha montada, leads subidos, cadência ativa
```

A cadência do lemlist é nativa de ponta a ponta: aquecimento no LinkedIn (visita, curtida, follow, endorse, conexão), email e DM combinados, condições por aceite de conexão e por email válido, e tarefas manuais para o que sai da automação. Os limites diários do LinkedIn e o aquecimento de caixa continuam valendo, e o ritmo seguro é respeitado em vez de atropelado.

Para outras ferramentas (Apollo, HeyReach, Smartlead e companhia), as skills seguem gerando a estratégia e a copy; a execução fica manual ou via automação própria (n8n, Zapier, Make).

---

## Como invocar uma skill

Skills de plugin são namespaced. Todas ficam disponíveis como `/nl-outreach:<nome-da-skill>`:

```
/nl-outreach:icp-definer
/nl-outreach:cold-call-script Head of Sales em SaaS Series A
/nl-outreach:copywriting-first-touch
```

O Claude também invoca skills automaticamente quando o pedido bate com a `description` do `SKILL.md`. Você não precisa lembrar do nome exato.

---

## Catálogo de skills

### Setup e dimensionamento (extensões locais)

| Skill | O que faz |
|---|---|
| `outreach-onboarding` | Orquestra setup inicial: pergunta onde salvar brief, coleta contexto, invoca 8 skills em sequência, materializa `outreach-brief.md` |
| `tam-sam-som-sizer` | Calcula TAM/SAM/SOM com top-down e bottom-up, gera 3 cenários (conservador/realista/agressivo) e implicações de capacity |

### Estratégia e pesquisa

| Skill | O que faz |
|---|---|
| `icp-definer` | Define e prioriza ICPs estreitos (trigger-based, não demográficos) para outbound |
| `persona-definer` | Identifica e prioriza buyer personas no nível de contato |
| `persona-insights-analysis` | Extrai inteligência de persona a partir de transcrições de calls |
| `competitor-finder` | Análise competitiva, posicionamento e ângulos de diferenciação |
| `deep-company-analyser` | Deep-dive em uma conta — pains, triggers, linguagem do cliente |
| `market-research-edp` | Pesquisa de mercado SaaS focada em Existential Data Points |
| `pain-identifier` | Mapeia pains baseados em sinais de growth, tech stack e hiring |
| `trigger-finder` | Detecta eventos-gatilho (funding, hiring, M&A, mudança de tool) |
| `niche-data-finder` | Encontra fontes de dados B2B com sinal de buying intent |

### Targeting e list building

| Skill | O que faz |
|---|---|
| `company-finder` | Traduz ICP em filtros para encontrar empresas |
| `people-finder` | Configura people database para encontrar contatos |
| `list-builder` | Constrói listas de prospects a partir do ICP |
| `value-prop-lister` | Extrai e organiza todas as value props de um site |
| `offer-definer` | Transforma feature lists em ofertas outcome-focused |

### Copywriting

| Skill | O que faz |
|---|---|
| `copywriting-first-touch` | Primeiro email da sequência (cold) |
| `copywriting-follow-up` | Follow-ups após no-reply |
| `copywriting-ic-sequence` | Sequência de 3 emails para Individual Contributors |
| `copywriting-manager-sequence` | Sequência de 3 emails para Managers |
| `copywriting-vp-sequence` | Sequência de 3 emails para VP-level |
| `copywriting-refiner` | Auditoria estrita e reescrita contra checklist de qualidade |
| `copywriting-analyzer` | Score e benchmark contra critérios de 8.5%+ reply rate |
| `cta-designer` | CTAs personalizados que abrem conversa em vez de pedir reunião |

### LinkedIn e cold call

| Skill | O que faz |
|---|---|
| `linkedin-outbound-angle` | Lê perfil e propõe ângulo de ataque |
| `linkedin-sequence` | Sequência de 2 DMs pós-conexão |
| `cold-call-script` | Script de cold call com framework de 6 partes |

### Estratégia de campanha

| Skill | O que faz |
|---|---|
| `campaign-angle-finder` | Gera 3 ângulos distintos para uma sequência |
| `outbound-campaign-architect` | Desenha sequência completa baseada em ICP, canais e dados de campanha |
| `gtm-action-thinker` | Estressa ideias GTM até o limite (ideia + execução) |

### Resposta, pipeline e analytics

| Skill | O que faz |
|---|---|
| `reply-handler` | Como responder a réplicas, objeções e curiosos |
| `outbound-analyst` | Benchmark contra dados reais de 244K+ campanhas |
| `pipeline-analysis` | Análise de pipeline com dashboard visual |

### CRM e sales ops

| Skill | O que faz |
|---|---|
| `crm-duplicate-detector` | Detecta, pontua e resolve duplicatas em CRM |
| `claap-sales-opportunity-detector` | Lê transcripts de calls Claap atrás de upsell/expansion |

### Automação

| Skill | O que faz |
|---|---|
| `n8n-workflow-builder` | Constrói workflows n8n exportáveis em JSON |
| `n8n-debugger` | Debuga erros de n8n a partir de mensagem ou screenshot |
| `website-scraper` | Scraping de site para CSV |

### Utilitárias

| Skill | O que faz |
|---|---|
| `prompt-engineering` | Refina prompts soltos em prompts production-ready |
| `slide-deck-builder` | Gera `.pptx` a partir de PDF/Word/texto |

---

## Componentes além das skills

### Agent `outreach-strategist`

Subagent que age como Head of Growth virtual. Coordena workflows multi-step que envolvem várias skills (plano de outbound completo, diagnóstico de campanha que não converte, pivô de ICP, expansion). Lê `outreach-brief.md` e sempre termina com próximo passo concreto + métrica de sucesso.

Para invocar: digite `/agents` e selecione `outreach-strategist`, ou peça "estratégia completa de outbound".

### Hook `SessionStart` — carregamento automático do brief

Toda sessão Claude Code que tenha o plugin ativo dispara o script `scripts/load-outreach-brief.py`, que procura nesta ordem:

1. `./outreach-brief.md` no CWD
2. Path indicado em `./.outreach-brief-path` (ponteiro para outro local)
3. `~/.claude/outreach/default/brief.md`

Se encontrar: injeta o conteúdo como contexto adicional da sessão (até 60 KB). Se não encontrar: sugere rodar `/nl-outreach:onboard`.

### Command `/nl-outreach:onboard`

Alias curto para a skill `outreach-onboarding`. Equivalente a chamar a skill por extenso, mas mais rápido de digitar.

---

## Instalação

### 1. Claude Code CLI — `--plugin-dir` (forma primária)

Aponte o Claude Code para a pasta `plugin/` do repo clonado:

```bash
claude --plugin-dir /caminho/para/next-level-outreach/plugin
```

Recarregar após editar uma skill, sem reiniciar a sessão:

```
/reload-plugins
```

### 2. Claude Code CLI — clone direto

```bash
git clone https://github.com/henriquecaner/next-level-outreach.git
cd next-level-outreach
claude --plugin-dir plugin
```

### 3. Claude Cowork — admin (plugin completo via marketplace privada)

1. Baixar [`nl-outreach-1.1.1.zip`](https://github.com/henriquecaner/next-level-outreach/releases/download/v1.1.1/nl-outreach-1.1.1.zip) (~180 KB, dentro do limite de 50 MB do Cowork)
2. Abrir Claude Desktop → **Organization settings → Plugins**
3. Clicar **Add plugins → Upload a file**
4. Na primeira vez, deixar **Upload to a new marketplace** marcado e dar um nome (ex: `nl-outreach`)
5. Arrastar `nl-outreach-1.1.1.zip` e clicar **Upload**
6. Para liberar para a org, ir em **Plugins → nl-outreach → Enable**

Depois disso, qualquer membro da org vê o plugin em **Customize → Plugins** e ativa com um clique. As 40 skills aparecem no namespace `nl-outreach` automaticamente.

### 4. Claude Cowork — usuário individual (skills avulsas via Customize)

Útil quando você não é admin ou só quer 2-3 skills específicas:

1. Baixar [`nl-outreach-1.1.1-skills-individual.zip`](https://github.com/henriquecaner/next-level-outreach/releases/download/v1.1.1/nl-outreach-1.1.1-skills-individual.zip)
2. Extrair o bundle — você terá 40 ZIPs separados (`outreach-onboarding.zip`, `icp-definer.zip`, etc.)
3. No Claude Desktop, ícone de configurações → **Customize → Skills**
4. Clicar **+ Create skill → Upload**
5. Selecionar o ZIP da skill desejada
6. Repetir para cada skill que quiser

Skills uploadadas individualmente ficam privadas à sua conta (em planos Team/Enterprise você pode compartilhar com a org).

---

## Compatibilidade

| Componente | Claude Code CLI | Cowork desktop | Notas |
|---|---|---|---|
| 40 skills (`/nl-outreach:*`) | ✅ funciona | ✅ funciona | Markdown puro, universal |
| Command `/nl-outreach:onboard` | ✅ | ✅ | Markdown, universal |
| Agent `outreach-strategist` | ✅ acessível via `/agents` | ✅ acessível via `/agents` | Markdown, universal |
| Hook `SessionStart` (script Python) | ✅ dispara automaticamente | ⚠️ pode não disparar | Limitação conhecida do Cowork ([#11509](https://github.com/anthropics/claude-code/issues/11509), [#27398](https://github.com/anthropics/claude-code/issues/27398)). Mitigação abaixo |

**Se o hook não disparar no Cowork** (o brief não é injetado automaticamente), o fallback é trivial:

- A skill `outreach-onboarding` detecta brief existente quando você roda ela
- O agent `outreach-strategist` sempre lê `outreach-brief.md` no início via Read tool
- Você pode forçar manualmente pedindo ao Claude: "carregue o `outreach-brief.md` como contexto da empresa"

O hook é uma conveniência. Se ele falhar, o plugin continua 100% funcional. Você só perde o auto-load no início da sessão.

### Limitações conhecidas do Cowork (research preview)

- **Context budget de skills**: Cowork aloca ~2% do context window para skills. Com 40 skills no plugin, isso pode ser apertado em sessões longas. Desative skills que você não usa em **Customize → Plugins → nl-outreach**
- **Plugin não montado no container**: bug ocasional ([#31542](https://github.com/anthropics/claude-code/issues/31542)) onde o plugin aparece como instalado/habilitado mas nem todas as skills carregam. Workaround: desabilitar e reabilitar o plugin
- **Regulated workloads**: Anthropic recomenda não usar Cowork para dados regulados (saúde, financeiro estrito) por enquanto, dado que está em research preview com acesso à internet

---

## Empacotamento

**Fluxo recomendado**: o workflow `.github/workflows/release.yml` já cuida de empacotamento e publicação. Para cortar uma release nova:

1. Bump em `plugin/.claude-plugin/plugin.json`
2. Adicionar entrada `## [X.Y.Z]` no `plugin/CHANGELOG.md`
3. `git tag vX.Y.Z && git push origin vX.Y.Z`

O workflow lê a versão do `plugin.json`, monta os 2 ZIPs (plugin completo + bundle de 40 skills individuais), extrai release notes da seção do `CHANGELOG.md` e publica em `releases/tag/vX.Y.Z`. O plugin é empacotado de dentro de `plugin/`, então o conteúdo (`skills/`, `hooks/`, etc.) fica na raiz do ZIP; a `LICENSE` da raiz do repo é anexada à parte.

Para regerar manualmente (caso queira testar antes de tagar), a partir da raiz do repo:

```bash
VERSION=$(python3 -c "import json; print(json.load(open('plugin/.claude-plugin/plugin.json'))['version'])")

# plugin completo (conteúdo na raiz do ZIP) + LICENSE da raiz do repo
mkdir -p dist
( cd plugin && zip -rq "../dist/nl-outreach-${VERSION}.zip" \
    .claude-plugin skills agents commands hooks scripts README.md CHANGELOG.md \
    -x "*.DS_Store" "*.git*" )
zip -q "dist/nl-outreach-${VERSION}.zip" LICENSE

# skills individuais (cada skill em seu próprio ZIP)
mkdir -p dist/skills
( cd plugin/skills && for d in */; do
    zip -rq "../../dist/skills/${d%/}.zip" "${d%/}" -x "*.DS_Store"
  done )

# bundle (para upload em Customize → Skills do Cowork)
( cd dist && zip -rq "nl-outreach-${VERSION}-skills-individual.zip" skills )
```

---

## Estrutura do plugin

```
next-level-outreach/                 # monorepo (privado)
├── plugin/                          # o plugin (esta pasta)
│   ├── .claude-plugin/
│   │   └── plugin.json              # manifest do plugin (name: nl-outreach)
│   ├── skills/                      # 40 skills (cada uma tem seu SKILL.md)
│   │   ├── outreach-onboarding/     # extensão local
│   │   ├── tam-sam-som-sizer/       # extensão local
│   │   ├── icp-definer/
│   │   └── ...
│   ├── agents/
│   │   └── outreach-strategist.md   # Head of Growth virtual
│   ├── commands/
│   │   └── onboard.md               # alias /nl-outreach:onboard
│   ├── hooks/
│   │   └── hooks.json               # SessionStart hook
│   ├── scripts/
│   │   └── load-outreach-brief.py   # script Python do hook
│   ├── README.md
│   └── CHANGELOG.md
├── engine/                          # motor de execução (Unipile/Cloudflare)
├── strategy/                        # docs de produto
├── dist/                            # ZIPs gerados (gitignored)
├── LICENSE                          # proprietária (raiz do monorepo)
└── README.md                        # visão geral do monorepo
```

Cada `SKILL.md` tem frontmatter YAML com `name` e `description`. O Claude usa a `description` para decidir quando invocar a skill automaticamente.

---

## Desenvolvimento

Editar uma skill existente:

```bash
$EDITOR plugin/skills/icp-definer/SKILL.md
```

Recarregar dentro da sessão Claude Code:

```
/reload-plugins
```

Adicionar uma skill nova:

```bash
mkdir -p plugin/skills/minha-skill
$EDITOR plugin/skills/minha-skill/SKILL.md
```

Testar antes de commitar:

```bash
claude --plugin-dir plugin
/nl-outreach:minha-skill
```

---

## Versionamento

Versão atual: `1.1.1` (campo `version` em `plugin/.claude-plugin/plugin.json`).

Suba esse campo a cada release interna. Sem ele, cada commit no Git conta como nova versão pelo SHA.

### Histórico

- `1.1.1` — security: hardening do hook `SessionStart` contra path traversal via `.outreach-brief-path`. Polish: 40/40 frontmatters em EN, CI workflows, demo SVG animado. Sem mudança funcional pro usuário final
- `1.1.0` — adiciona `outreach-onboarding`, `tam-sam-som-sizer`, agent `outreach-strategist`, command `/nl-outreach:onboard` e hook `SessionStart`. Plugin renomeado para **Next Level B2B Outreach** (slug `nl-outreach`).
- `1.0.0` — release inicial com 38 skills (publicada como `outreach`)

Mudanças detalhadas em [CHANGELOG.md](./CHANGELOG.md).

---

## Licença

Proprietário — todos os direitos reservados. Ver [LICENSE](../LICENSE).

---

## Autor

<div align="center">

### Henrique Caner

[![LinkedIn](https://img.shields.io/badge/LinkedIn-henriquecaner-0A66C2?logo=linkedin&logoColor=white)](https://linkedin.com/in/henriquecaner)
[![Instagram](https://img.shields.io/badge/Instagram-@henriquecaner-E4405F?logo=instagram&logoColor=white)](https://instagram.com/henriquecaner)
[![X](https://img.shields.io/badge/X-@hcaner-000000?logo=x&logoColor=white)](https://x.com/hcaner)
[![Email](https://img.shields.io/badge/Email-henriquecaner@gmail.com-D14836?logo=gmail&logoColor=white)](mailto:henriquecaner@gmail.com)

Feito para times que vivem em outbound e querem deixar Claude fazer o trabalho repetitivo.

</div>
