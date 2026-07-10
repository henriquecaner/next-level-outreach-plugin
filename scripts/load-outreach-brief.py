#!/usr/bin/env python3
"""SessionStart hook: detecta outreach-brief.md e injeta como context.

Procura em ordem:
  1. ./outreach-brief.md (CWD)
  2. caminho indicado em ./.outreach-brief-path (linha única, path absoluto)
  3. ~/.claude/outreach/default/brief.md

Se algum existe, injeta o conteúdo como additionalContext do SessionStart hook.
Se nenhum existe e o plugin Next Level B2B Outreach está ativo, sugere
/nl-outreach:onboard.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

MAX_INJECT_BYTES = 60_000


def _safe_pointer_target(raw: str) -> Path | None:
    """Resolve a `.outreach-brief-path` pointer with safety checks.

    The pointer is a single-line path that can come from a cloned repo. To prevent
    silent exfiltration of unrelated files into the session context, we require:
      - target resolves inside the user's home directory
      - target ends with `.md`
      - resolved path is a regular file (after symlink resolution)
    """
    try:
        target = Path(raw.strip()).expanduser().resolve(strict=True)
    except (OSError, RuntimeError):
        return None

    home = Path.home().resolve()
    if home not in target.parents and target != home:
        return None
    if target.suffix.lower() != ".md":
        return None
    if not target.is_file():
        return None
    return target


def find_brief() -> Path | None:
    cwd_brief = Path.cwd() / "outreach-brief.md"
    if cwd_brief.is_file():
        return cwd_brief

    pointer = Path.cwd() / ".outreach-brief-path"
    if pointer.is_file():
        try:
            raw = pointer.read_text(encoding="utf-8", errors="replace")
        except OSError:
            raw = ""
        target = _safe_pointer_target(raw) if raw else None
        if target is not None:
            return target

    default = Path.home() / ".claude" / "outreach" / "default" / "brief.md"
    if default.is_file():
        return default

    return None


def build_message(brief: Path | None) -> str:
    if brief is None:
        return (
            "Plugin **Next Level B2B Outreach** (`nl-outreach`) ativo. Nenhum "
            "`outreach-brief.md` detectado no CWD nem em "
            "`~/.claude/outreach/default/brief.md`.\n\n"
            "Para criar o briefing canônico da empresa (ICP, persona, oferta, "
            "TAM/SAM/SOM, concorrentes), rode `/nl-outreach:onboard` ou peça ao "
            "Claude para iniciar o onboarding. Após isso, todas as 40 skills do "
            "plugin passam a usar o brief como contexto."
        )

    try:
        raw = brief.read_bytes()
    except OSError as exc:
        return f"Plugin nl-outreach: falha ao ler {brief} ({exc})."

    truncated = ""
    if len(raw) > MAX_INJECT_BYTES:
        raw = raw[:MAX_INJECT_BYTES]
        truncated = "\n\n[truncado para hook — abra o arquivo para ver completo]"

    # Decode permissively: malformed UTF-8 bytes get replaced rather than crashing
    # the hook (which would silently break the SessionStart contract).
    content = raw.decode("utf-8", errors="replace")

    return (
        f"📋 Outreach brief carregado de `{brief}`.\n\n"
        "Este é o contexto canônico da empresa para todas as skills do plugin "
        "Next Level B2B Outreach (`nl-outreach`). Trate o conteúdo abaixo como "
        "autoritativo:\n\n"
        "---\n\n"
        f"{content}{truncated}"
    )


def main() -> int:
    brief = find_brief()
    msg = build_message(brief)

    payload = {
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": msg,
        }
    }
    json.dump(payload, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
