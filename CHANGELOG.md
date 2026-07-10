# Changelog

Todas as mudanças relevantes ficam aqui. Formato baseado em [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versionamento [SemVer](https://semver.org/lang/pt-BR/).

## [Unreleased]

## [2.0.0] — 2026-07-10

First release from the standalone public repository. Versions 1.0.0–1.1.1 were
released in the original monorepo (`next-level-outreach`).

### Changed
- The plugin now lives in its own public repository, `next-level-outreach-plugin`,
  split out from the internal product monorepo.
- README rewritten in English, with two clearly separated install paths — Claude
  Code (terminal CLI) and Claude Cowork (desktop app) — each with a step-by-step
  setup and initialization guide.
- Install adapted for a standalone layout: the plugin now lives at the repo root,
  so the Claude Code path is `--plugin-dir .` (was `--plugin-dir plugin` in the
  monorepo).
- Hero banner is now served as a vector SVG (was a rasterized PNG) so the title
  and taglines stay sharp at any width. Hero text translated to English.

### Added
- `.github/assets/` bundled directly in the repo (hero SVG/PNG, animated onboarding
  demo SVG, social preview) so the README renders standalone.
- v2.0.0 release ships both ZIPs: the full plugin and the 40-skill individual bundle
  for Claude Cowork.

### Note
- No functional change to the 40 skills, the `outreach-strategist` agent, the
  `/nl-outreach:onboard` command, or the `SessionStart` hook since 1.1.1. This is a
  distribution and documentation release.

## [1.1.1] — 2026-05-08

### Security
- `scripts/load-outreach-brief.py`: hardened the `.outreach-brief-path` pointer
  resolution against path traversal. The pointer must now resolve (with
  `strict=True`) to a `.md` file inside the user's home directory; pointers
  outside the home tree, non-`.md` extensions, or unresolvable paths are rejected.
  Closes a vector where a cloned repository could ship a pointer file targeting
  arbitrary local files (`~/.ssh/*`, `~/.aws/credentials`, etc.) and have their
  contents injected as session context on next `claude` invocation.
- Hook now reads the brief as bytes and decodes UTF-8 with `errors="replace"`,
  so non-UTF-8 content no longer crashes the SessionStart hook silently.
- Truncation at `MAX_INJECT_BYTES` is now byte-accurate (was char-based,
  inconsistent for multi-byte content).

### Changed
- All 40 skill `description` frontmatters are now in English for consistent
  automatic-invocation matching (previously 2 skills had Portuguese descriptions:
  `outreach-onboarding`, `tam-sam-som-sizer`). Skill bodies remain unchanged.
- `outreach-onboarding`: resolved internal contradiction between the orchestration
  table (which marked `pain-identifier` as obligatory step 8) and the prose
  (which previously called both step 8 and step 9 optional). Now `pain-identifier`
  is unambiguously part of the 8 obligatory skills, and only `trigger-finder`
  (step 9) is optional. This matches the README claim of "8 skills em sequência".
- `outreach-strategist` agent: removed `Bash` from its tools list — a strategy
  agent has no need to execute shell commands; reduces blast radius.
- `icp-definer` and `trigger-finder` descriptions now cross-reference each other
  to disambiguate automatic invocation when the user mentions both ICP and
  triggers in the same prompt.
- `claap-sales-opportunity-detector`: now opens with an explicit prerequisite
  note that the Claap MCP server must be installed and authenticated.
- `company-finder` and `people-finder`: each now opens with a tool-note pointing
  users on Apollo, Clay, ZoomInfo, etc. to the equivalence table in the README.

### Added
- GitHub Actions CI: `validate-skills.yml` (frontmatter + name/dir check),
  `validate-manifest.yml` (plugin.json + CHANGELOG version sync),
  `lint-hook.yml` (Python compile + ruff + 2 smoke tests),
  `release.yml` (auto-build ZIPs and publish on tag push).
- `.github/ISSUE_TEMPLATE/*` (bug + feature + config), `PULL_REQUEST_TEMPLATE.md`,
  `FUNDING.yml`.
- `.github/assets/`: hero banner (SVG + PNG, 1280×360), social preview
  (SVG + PNG, 1280×640), animated demo SVG of `/nl-outreach:onboard`.
- Repository "Quem usa" / "Featured" sections + 12 platform compatibility
  badges in the README.
- `CHANGELOG.md` itself (this file), now also packaged inside the release ZIP.

### Hygiene
- `.gitignore`: `.claude/settings.local.json`, `__pycache__/`, `*.pyc`.
- Removed stray `.DS_Store` files from the working tree.
- README updated `nl-outreach-1.1.0.zip` size figure to reflect the larger
  ZIP after CHANGELOG and refreshed README were included.

## [1.1.0] — 2026-05-08

### Added
- Skill `outreach-onboarding` que orquestra setup inicial em 8 etapas e materializa `outreach-brief.md`.
- Skill `tam-sam-som-sizer` para dimensionamento TAM/SAM/SOM com 3 cenários e implicações de capacity.
- Agent `outreach-strategist` que age como Head of Growth virtual e coordena planos compostos.
- Command `/nl-outreach:onboard` como alias curto para a skill de onboarding.
- Hook `SessionStart` (`scripts/load-outreach-brief.py`) que injeta automaticamente o brief no contexto da sessão.
- Distribuição em ZIP individual por skill (40 ZIPs separados) para upload no Claude Cowork via Customize → Skills.
- Bundle `nl-outreach-1.1.0-skills-individual.zip` agregando todos os ZIPs avulsos.
- Documentação de compatibilidade com Claude Cowork e workarounds para limitações conhecidas (issues [#11509](https://github.com/anthropics/claude-code/issues/11509), [#27398](https://github.com/anthropics/claude-code/issues/27398), [#31542](https://github.com/anthropics/claude-code/issues/31542)).

### Changed
- Plugin renomeado de `outreach` para `nl-outreach` (Next Level B2B Outreach).
- README reescrito como landing page com Quickstart de 60 segundos, catálogo de skills por categoria e tabela de equivalência multi-ferramenta (lemlist, Outreach, Apollo, HeyReach, Smartlead, Salesloft, etc.).
- Distribuição via marketplace local (`/plugin marketplace add henriquecaner/next-level-outreach`).

## [1.0.0] — 2026-05-07

### Added
- Release inicial com 38 skills cobrindo outbound, copywriting, ICP/persona, pesquisa de mercado, automação n8n e analytics.
- Manifest do plugin e marketplace local em `.claude-plugin/`.
- Empacotamento como `outreach.zip` para upload no Claude Cowork.

[Unreleased]: https://github.com/henriquecaner/next-level-outreach-plugin/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/henriquecaner/next-level-outreach-plugin/releases/tag/v2.0.0
[1.1.1]: https://github.com/henriquecaner/next-level-outreach/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/henriquecaner/next-level-outreach/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/henriquecaner/next-level-outreach/releases/tag/v1.0.0
