<div align="center">

<a href="https://github.com/henriquecaner/next-level-outreach-plugin">
  <img src=".github/assets/hero.svg" alt="Next Level B2B Outreach — 40 Claude Code skills · canonical briefing · agent strategist" width="100%"/>
</a>

# Next Level B2B Outreach

**A Claude Code plugin with 40 B2B outbound skills plus a canonical briefing that persists across sessions.**

Slug: `nl-outreach` · Fill in the company briefing once, and a hook loads it into
every session. An agent strategist handles multi-step plans. Ready-to-upload ZIPs
for Claude Cowork.

Tuned for **lemlist**, but it works just as well with any automated cold email and personalized LinkedIn DM platform (Outreach, Salesloft, Apollo, HeyReach, Smartlead, La Growth Machine, and the like).

With lemlist's official MCP connected, Claude builds and launches the cadence inside the tool itself, not just the copy. See [Orchestration via MCP](#orchestration-via-mcp-lemlist).

[![Skills](https://img.shields.io/badge/skills-40-purple)](#skill-catalog)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-compatible-D97757)](https://docs.claude.com/en/docs/claude-code)
[![Claude Cowork](https://img.shields.io/badge/Claude%20Cowork-ready-D97757)](#installation)

[Quickstart](#quickstart-60-seconds) · [Download](#download) · [Skills](#skill-catalog) · [MCP](#orchestration-via-mcp-lemlist) · [Installation](#installation) · [Compatibility](#compatibility) · [Author](#author)

</div>

---

## What it is

B2B outbound runs on context you repeat constantly. Every session with Claude, you re-explain the same company: ICP, persona, value props, offers, competitors, pains. Time lost, plus drift between the artifacts each skill produces.

**Next Level B2B Outreach** fixes this in two parts. The `/nl-outreach:onboard` command invokes 8 skills in sequence (deep-company-analyser, value-prop-lister, offer-definer, icp-definer, persona-definer, competitor-finder, tam-sam-som-sizer, pain-identifier) and writes the result to `outreach-brief.md`. The `SessionStart` hook loads that briefing every time you open a session. Claude starts already knowing who you are, who you sell to, and what you sell.

You describe the company once. After that, any of the 40 skills (cold email copy, pipeline analysis, a LinkedIn sequence, n8n debugging) receives the context ready to go. No re-asking.

---

## Why it matters

Most outbound skills live in isolation. You open one to write a cold email, close it, open another to define an ICP, close it. Each one asks for the briefing from scratch. The result: copy that doesn't match the strategy, an ICP that shifts from skill to skill, and you reconciling everything by hand.

`nl-outreach` treats the briefing as a single source. Onboarding feeds one file, and the other skills read from it. Change something in the brief (a new value prop, an adjusted persona, a new competitor) and every skill uses the updated version in the next session. No magic orchestration. It's a file on disk that the hook injects into context.

---

## Works with any cold outreach tool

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

The plugin was written out of hands-on outbound with **lemlist**. Several skills reference that tool's flow directly (filters, signals, people database, integration via n8n and API). For lemlist users, the fit is menu-for-menu and works great.

The reasoning behind the skills (ICP prioritization, persona definition, message sequencing, copy angles, reply-rate benchmarks, cold-call scripts, objection handling) is platform-independent. It works with any cold outreach stack that supports automation and personalization. Direct equivalents where the plugin applies:

| Category | Equivalent tools |
|---|---|
| **Cold email** (automated, personalized sequences) | lemlist, Outreach, Salesloft, Apollo, Reply.io, Smartlead, Instantly, Salesforge |
| **LinkedIn DM** (automated post-connection sending) | lemlist, HeyReach, La Growth Machine, Skylead, Dripify, Zopto |
| **Enrichment / prospecting** | lemlist, Apollo, Clay, Hunter, ZoomInfo, Dropcontact |
| **Workflow automation** | n8n, Zapier, Make, Workato |

When a skill gives you a step-by-step with a lemlist-specific menu name (e.g. "Signals → Funding raised"), translate it to the equivalent in your tool. The logic of the skills (the "what" and the "why") doesn't change. Only the "where to click" does.

---

## Highlights

- **40 skills** covering outbound, copywriting, ICP/persona, market research, n8n automation, and analytics
- **Tool-agnostic** — tuned for lemlist, but works with any cold email plus LinkedIn DM tool (Outreach, Apollo, HeyReach, Smartlead, Salesloft, etc.)
- **8-step onboarding** that produces a single briefing (`outreach-brief.md`)
- **`SessionStart` hook** loads the brief automatically at the start of each session
- **`outreach-strategist` agent** acts as a virtual Head of Growth and coordinates multiple skills
- **`/nl-outreach:onboard` command** as the entry point for initial setup
- **Distribution**: Claude Code CLI via `--plugin-dir` or a ZIP for Claude Cowork
- **40 separate ZIPs** for individual upload to Cowork (skill by skill)
- **Orchestration via MCP**: with lemlist's official MCP connected, Claude builds and launches the campaign directly in lemlist (campaign, steps, conditions, schedule, and leads)

---

## Quickstart (60 seconds)

```bash
git clone https://github.com/henriquecaner/next-level-outreach-plugin.git
cd next-level-outreach-plugin
claude --plugin-dir .
```

Inside the session:

```
/nl-outreach:onboard
```

The command asks where to save the brief, collects the company context (in bulk or guided), and runs 8 skills in sequence. At the end you have an `outreach-brief.md`. From the next session on, the `SessionStart` hook loads it automatically.

To test a specific skill:

```
/nl-outreach:icp-definer
/nl-outreach:cold-call-script Head of Sales at a Series A SaaS
/nl-outreach:copywriting-first-touch
```

### Onboarding demo

<div align="center">
  <img src=".github/assets/demo.svg" alt="Demo of /nl-outreach:onboard running 8 skills in sequence and generating outreach-brief.md" width="100%"/>
</div>

---

## Download

Two ways to run the plugin — pick the one that matches your setup:

- **Claude Code (terminal CLI)** — clone the repo, no download needed. See [Path A](#path-a--claude-code-terminal-cli).
- **Claude Cowork (desktop app)** — download a ZIP below and upload it in the app. See [Path B](#path-b--claude-cowork-desktop-app).

Current release — **v2.0.0** ([all releases](https://github.com/henriquecaner/next-level-outreach-plugin/releases)):

| Asset | Size | What it's for |
|---|---|---|
| [`nl-outreach-2.0.0.zip`](https://github.com/henriquecaner/next-level-outreach-plugin/releases/download/v2.0.0/nl-outreach-2.0.0.zip) | ~180 KB | Full plugin. Upload once as an organizational plugin in Claude Cowork |
| [`nl-outreach-2.0.0-skills-individual.zip`](https://github.com/henriquecaner/next-level-outreach-plugin/releases/download/v2.0.0/nl-outreach-2.0.0-skills-individual.zip) | ~170 KB | Bundle of 40 separate ZIPs. Upload skill by skill under **Customize → Skills** |

---

## How it works

The standard flow is: run `/nl-outreach:onboard` once, get the brief ready, then invoke skills as the day requires. When you need a composed plan (several skills in a specific order), call the `outreach-strategist` agent. It reads the brief, decides which skills to apply and in what sequence, and hands back a plan you approve or adjust before running.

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
                            SessionStart hook (every session)
                                          │
                                          ▼
                  the remaining 39 skills + strategist agent
                  receive the brief as ready context
```

---

## Orchestration via MCP (lemlist)

The skills design the strategy and write the copy. With [lemlist's official MCP](https://developer.lemlist.com/mcp/setup) connected to Claude Code or Cowork, Claude goes further and builds the cadence directly in lemlist: it creates the campaign, the email and LinkedIn steps, the flow conditions, the schedule, and uploads the leads. You stop copy-pasting into the editor.

The flow becomes design-to-deploy:

```
/nl-outreach:onboard            →  company brief
outbound-campaign-architect     →  sequence architecture
copy skills                     →  messages per step
        │  (you approve)
        ▼
lemlist MCP                     →  campaign built, leads uploaded, cadence live
```

The lemlist cadence is native end to end: LinkedIn warming (visit, like, follow, endorse, connect), email and DM combined, conditions on connection accepted and email valid, and manual tasks for whatever falls outside automation. LinkedIn's daily limits and inbox warming still apply, and a safe pace is respected rather than bulldozed.

For other tools (Apollo, HeyReach, Smartlead, and the like), the skills still generate the strategy and copy; execution stays manual or runs through your own automation (n8n, Zapier, Make).

---

## How to invoke a skill

Plugin skills are namespaced. They're all available as `/nl-outreach:<skill-name>`:

```
/nl-outreach:icp-definer
/nl-outreach:cold-call-script Head of Sales at a Series A SaaS
/nl-outreach:copywriting-first-touch
```

Claude also invokes skills automatically when your request matches the `description` in the `SKILL.md`. You don't have to remember the exact name.

---

## Skill catalog

### Setup and sizing

| Skill | What it does |
|---|---|
| `outreach-onboarding` | Orchestrates initial setup: asks where to save the brief, collects context, invokes 8 skills in sequence, produces `outreach-brief.md` |
| `tam-sam-som-sizer` | Calculates TAM/SAM/SOM top-down and bottom-up, generates 3 scenarios (conservative/realistic/aggressive) and capacity implications |

### Strategy and research

| Skill | What it does |
|---|---|
| `icp-definer` | Defines and prioritizes narrow ICPs (trigger-based, not demographic) for outbound |
| `persona-definer` | Identifies and prioritizes buyer personas at the contact level |
| `persona-insights-analysis` | Extracts persona intelligence from call transcripts |
| `competitor-finder` | Competitive analysis, positioning, and angles of differentiation |
| `deep-company-analyser` | Deep-dive on one account — pains, triggers, customer language |
| `market-research-edp` | SaaS market research focused on Existential Data Points |
| `pain-identifier` | Maps pains based on growth signals, tech stack, and hiring |
| `trigger-finder` | Detects trigger events (funding, hiring, M&A, tool changes) |
| `niche-data-finder` | Finds B2B data sources with buying-intent signal |

### Targeting and list building

| Skill | What it does |
|---|---|
| `company-finder` | Translates the ICP into filters to find companies |
| `people-finder` | Configures a people database to find contacts |
| `list-builder` | Builds prospect lists from the ICP |
| `value-prop-lister` | Extracts and organizes all value props from a website |
| `offer-definer` | Turns feature lists into outcome-focused offers |

### Copywriting

| Skill | What it does |
|---|---|
| `copywriting-first-touch` | First email in the sequence (cold) |
| `copywriting-follow-up` | Follow-ups after no reply |
| `copywriting-ic-sequence` | 3-email sequence for Individual Contributors |
| `copywriting-manager-sequence` | 3-email sequence for Managers |
| `copywriting-vp-sequence` | 3-email sequence for VP-level |
| `copywriting-refiner` | Strict audit and rewrite against a quality checklist |
| `copywriting-analyzer` | Scores and benchmarks against 8.5%+ reply-rate criteria |
| `cta-designer` | Personalized CTAs that open a conversation instead of asking for a meeting |

### LinkedIn and cold call

| Skill | What it does |
|---|---|
| `linkedin-outbound-angle` | Reads a profile and proposes an angle of attack |
| `linkedin-sequence` | 2-DM post-connection sequence |
| `cold-call-script` | Cold-call script with a 6-part framework |

### Campaign strategy

| Skill | What it does |
|---|---|
| `campaign-angle-finder` | Generates 3 distinct angles for a sequence |
| `outbound-campaign-architect` | Designs a full sequence based on ICP, channels, and campaign data |
| `gtm-action-thinker` | Stress-tests GTM ideas to the limit (idea + execution) |

### Reply, pipeline, and analytics

| Skill | What it does |
|---|---|
| `reply-handler` | How to respond to replies, objections, and the curious |
| `outbound-analyst` | Benchmarks against real data from 244K+ campaigns |
| `pipeline-analysis` | Pipeline analysis with a visual dashboard |

### CRM and sales ops

| Skill | What it does |
|---|---|
| `crm-duplicate-detector` | Detects, scores, and resolves CRM duplicates |
| `claap-sales-opportunity-detector` | Reads Claap call transcripts for upsell/expansion |

### Automation

| Skill | What it does |
|---|---|
| `n8n-workflow-builder` | Builds n8n workflows exportable as JSON |
| `n8n-debugger` | Debugs n8n errors from a message or screenshot |
| `website-scraper` | Scrapes a website to CSV |

### Utilities

| Skill | What it does |
|---|---|
| `prompt-engineering` | Refines loose prompts into production-ready ones |
| `slide-deck-builder` | Generates a `.pptx` from PDF/Word/text |

---

## Beyond the skills

### `outreach-strategist` agent

A subagent that acts as a virtual Head of Growth. It coordinates multi-step workflows spanning several skills (a full outbound plan, diagnosing a campaign that isn't converting, an ICP pivot, expansion). It reads `outreach-brief.md` and always ends with a concrete next step plus a success metric.

To invoke: type `/agents` and select `outreach-strategist`, or ask for a "full outbound strategy."

### `SessionStart` hook — automatic brief loading

Every Claude Code session with the plugin active runs the `scripts/load-outreach-brief.py` script, which looks in this order:

1. `./outreach-brief.md` in the CWD
2. The path in `./.outreach-brief-path` (a pointer to another location)
3. `~/.claude/outreach/default/brief.md`

If found: it injects the content as extra session context (up to 60 KB). If not found: it suggests running `/nl-outreach:onboard`.

### `/nl-outreach:onboard` command

A short alias for the `outreach-onboarding` skill. Equivalent to calling the skill by its full name, just faster to type.

---

## Installation

Two ways to run the plugin. Pick the one that matches your setup — you don't need both.

- **[Path A — Claude Code (terminal CLI)](#path-a--claude-code-terminal-cli)** — clone the repo and point Claude Code at it. Best for developers; the `SessionStart` hook auto-loads your brief.
- **[Path B — Claude Cowork (desktop app)](#path-b--claude-cowork-desktop-app)** — upload a ZIP in the desktop app. No terminal needed.

---

### Path A — Claude Code (terminal CLI)

**Prerequisites:** [Claude Code](https://docs.claude.com/en/docs/claude-code) installed (the `claude` command), `git`, and Python 3 (used by the `SessionStart` hook).

**Install**

1. Clone the repo:
   ```bash
   git clone https://github.com/henriquecaner/next-level-outreach-plugin.git
   cd next-level-outreach-plugin
   ```
2. Launch Claude Code with the plugin loaded (it lives at the repo root, so the path is `.`):
   ```bash
   claude --plugin-dir .
   ```
   From another directory, pass the full path instead: `claude --plugin-dir /path/to/next-level-outreach-plugin`.
3. Confirm it loaded — type `/` and you should see the `nl-outreach:*` commands.

**Initialize (first run)**

4. Inside the session, run onboarding:
   ```
   /nl-outreach:onboard
   ```
   It asks where to save the brief, collects your company context (bulk or guided), runs 8 skills in sequence, and writes `outreach-brief.md`.
5. Check the result: you now have an `outreach-brief.md` in the folder. That's your single source of truth.

**Everyday use**

- From the next session on, start `claude` in the same folder and the `SessionStart` hook loads the brief automatically. (Working elsewhere? Point `./.outreach-brief-path` at the brief's location.)
- Invoke any skill directly: `/nl-outreach:icp-definer`, `/nl-outreach:copywriting-first-touch`, `/nl-outreach:cold-call-script Head of Sales at a Series A SaaS`.
- Edited a skill? Reload without restarting: `/reload-plugins`.

---

### Path B — Claude Cowork (desktop app)

Two options, depending on whether you're an org admin or a single user. **B1 is recommended** — it installs all 40 skills at once.

#### B1. Full plugin — org admin (recommended)

1. Download [`nl-outreach-2.0.0.zip`](https://github.com/henriquecaner/next-level-outreach-plugin/releases/download/v2.0.0/nl-outreach-2.0.0.zip) (~180 KB, within Cowork's 50 MB limit).
2. Open **Claude Desktop → Organization settings → Plugins**.
3. Click **Add plugins → Upload a file**.
4. The first time, leave **Upload to a new marketplace** checked and give it a name (e.g. `nl-outreach`).
5. Drag in the ZIP and click **Upload**.
6. Enable it for the org: **Plugins → nl-outreach → Enable**.
7. Any org member now sees it under **Customize → Plugins** and turns it on with one click. All 40 skills show up in the `nl-outreach` namespace.

**Initialize:** open a chat and run `/nl-outreach:onboard` (or ask "run the outreach onboarding"). Save the resulting `outreach-brief.md` somewhere you can re-load it — then read the hook note below.

#### B2. Individual skills — single user

Use this when you're not an admin, or you only want a few skills.

1. Download [`nl-outreach-2.0.0-skills-individual.zip`](https://github.com/henriquecaner/next-level-outreach-plugin/releases/download/v2.0.0/nl-outreach-2.0.0-skills-individual.zip).
2. Extract it — you'll get 40 separate ZIPs (`outreach-onboarding.zip`, `icp-definer.zip`, and so on).
3. In Claude Desktop: settings icon → **Customize → Skills**.
4. Click **+ Create skill → Upload** and pick a skill's ZIP.
5. Repeat for each skill you want. Start with `outreach-onboarding` so you can build the brief.

Skills uploaded this way stay private to your account (on Team/Enterprise plans you can share them with the org).

**Initialize:** run `outreach-onboarding` first to produce `outreach-brief.md`, then use the rest.

> **Cowork note — the auto-load hook may not fire.** The `SessionStart` hook that injects the brief has a known Cowork limitation (see [Compatibility](#compatibility)). If the brief isn't picked up automatically, just tell Claude: "load `outreach-brief.md` as company context." Everything else works the same.

---

## Compatibility

| Component | Claude Code CLI | Cowork desktop | Notes |
|---|---|---|---|
| 40 skills (`/nl-outreach:*`) | ✅ works | ✅ works | Pure Markdown, universal |
| `/nl-outreach:onboard` command | ✅ | ✅ | Markdown, universal |
| `outreach-strategist` agent | ✅ via `/agents` | ✅ via `/agents` | Markdown, universal |
| `SessionStart` hook (Python script) | ✅ fires automatically | ⚠️ may not fire | Known Cowork limitation ([#11509](https://github.com/anthropics/claude-code/issues/11509), [#27398](https://github.com/anthropics/claude-code/issues/27398)). Mitigation below |

**If the hook doesn't fire in Cowork** (the brief isn't injected automatically), the fallback is trivial:

- The `outreach-onboarding` skill detects an existing brief when you run it
- The `outreach-strategist` agent always reads `outreach-brief.md` up front via the Read tool
- You can force it manually by asking Claude: "load `outreach-brief.md` as company context"

The hook is a convenience. If it fails, the plugin still works fully. You only lose the auto-load at session start.

### Known Cowork limitations (research preview)

- **Skill context budget**: Cowork allocates ~2% of the context window to skills. With 40 skills in the plugin, that can get tight in long sessions. Disable skills you don't use under **Customize → Plugins → nl-outreach**
- **Plugin not mounted in the container**: an occasional bug ([#31542](https://github.com/anthropics/claude-code/issues/31542)) where the plugin shows as installed/enabled but not all skills load. Workaround: disable and re-enable the plugin
- **Regulated workloads**: Anthropic recommends against using Cowork for regulated data (healthcare, strict financial) for now, given it's in research preview with internet access

---

## Packaging

Cut a new release by tagging:

1. Bump the `version` field in `.claude-plugin/plugin.json`
2. Add a `## [X.Y.Z]` entry to `CHANGELOG.md`
3. `git tag vX.Y.Z && git push origin vX.Y.Z`

To build the ZIPs manually (e.g. to test before tagging), from the repo root:

```bash
VERSION=$(python3 -c "import json; print(json.load(open('.claude-plugin/plugin.json'))['version'])")

# full plugin (contents at the ZIP root)
mkdir -p dist
zip -rq "dist/nl-outreach-${VERSION}.zip" \
    .claude-plugin skills agents commands hooks scripts README.md CHANGELOG.md \
    -x "*.DS_Store" "*.git*"

# individual skills (each skill in its own ZIP)
mkdir -p dist/skills
( cd skills && for d in */; do
    zip -rq "../dist/skills/${d%/}.zip" "${d%/}" -x "*.DS_Store"
  done )

# bundle (for upload under Cowork's Customize → Skills)
( cd dist && zip -rq "nl-outreach-${VERSION}-skills-individual.zip" skills )
```

---

## Repo structure

```
next-level-outreach-plugin/
├── .claude-plugin/
│   └── plugin.json              # plugin manifest (name: nl-outreach)
├── skills/                      # 40 skills (each has its own SKILL.md)
│   ├── outreach-onboarding/
│   ├── tam-sam-som-sizer/
│   ├── icp-definer/
│   └── ...
├── agents/
│   └── outreach-strategist.md   # virtual Head of Growth
├── commands/
│   └── onboard.md               # /nl-outreach:onboard alias
├── hooks/
│   └── hooks.json               # SessionStart hook
├── scripts/
│   └── load-outreach-brief.py   # the hook's Python script
├── README.md
└── CHANGELOG.md
```

Each `SKILL.md` has YAML frontmatter with a `name` and `description`. Claude uses the `description` to decide when to invoke the skill automatically.

---

## Development

Edit an existing skill:

```bash
$EDITOR skills/icp-definer/SKILL.md
```

Reload inside the Claude Code session:

```
/reload-plugins
```

Add a new skill:

```bash
mkdir -p skills/my-skill
$EDITOR skills/my-skill/SKILL.md
```

Test before committing:

```bash
claude --plugin-dir .
/nl-outreach:my-skill
```

---

## Versioning

Current version: `2.0.0` (the `version` field in `.claude-plugin/plugin.json`).

Bump that field on each release. Without it, every Git commit counts as a new version by SHA.

### History

- `2.0.0` — first release from this standalone public repo (split out of the internal monorepo). README rewritten in English with two step-by-step install paths (Claude Code CLI + Claude Cowork), vector SVG hero, assets bundled in-repo. No functional change to the skills since 1.1.1
- `1.1.1` — security: hardened the `SessionStart` hook against path traversal via `.outreach-brief-path`. Polish: 40/40 frontmatters in EN, CI workflows, animated demo SVG. No functional change for the end user
- `1.1.0` — adds `outreach-onboarding`, `tam-sam-som-sizer`, the `outreach-strategist` agent, the `/nl-outreach:onboard` command, and the `SessionStart` hook. Plugin renamed to **Next Level B2B Outreach** (slug `nl-outreach`)
- `1.0.0` — initial release with 38 skills (published as `outreach`)

Detailed changes in [CHANGELOG.md](./CHANGELOG.md).

---

## License

All rights reserved. © 2026 Henrique Caner.

---

## Author

<div align="center">

### Henrique Caner

[![LinkedIn](https://img.shields.io/badge/LinkedIn-henriquecaner-0A66C2?logo=linkedin&logoColor=white)](https://linkedin.com/in/henriquecaner)
[![Instagram](https://img.shields.io/badge/Instagram-@henriquecaner-E4405F?logo=instagram&logoColor=white)](https://instagram.com/henriquecaner)
[![X](https://img.shields.io/badge/X-@hcaner-000000?logo=x&logoColor=white)](https://x.com/hcaner)
[![Email](https://img.shields.io/badge/Email-henriquecaner@gmail.com-D14836?logo=gmail&logoColor=white)](mailto:henriquecaner@gmail.com)

Built for teams that live in outbound and want Claude to do the repetitive work.

</div>
