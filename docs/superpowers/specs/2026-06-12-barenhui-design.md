# 八人会 Skill Design

## Goal

Create a Codex Skill named `barenhui` with the user-facing display name「八人会」. The skill convenes eight fixed, lightly defined Chinese-speaking personas to critique text works with warmth, sharpness, conflict, and literary texture, then provide concrete revision suggestions.

## Scope

The skill targets text works: fiction, scripts, essays, proposals, product copy, creative briefs, and draft writing. It does not primarily target film or broad media review. It does not rewrite full text by default.

## Architecture

The skill package lives under `.agents/skills/barenhui/` so Codex can discover it as a repository-scoped skill.

- `.agents/skills/barenhui/SKILL.md` contains trigger metadata, default workflow, voice rules, subagent fallback, and safety boundaries.
- `.agents/skills/barenhui/references/members.md` contains the eight fixed member cards and stable conflict axes.
- `.agents/skills/barenhui/references/output-protocol.md` contains the required response flow, consensus notes, and revision advice format.
- `.agents/skills/barenhui/agents/openai.yaml` contains UI metadata with display name「八人会」.

## Behavior

When invoked, Codex should read both reference files, determine whether the user supplied enough text, and produce a Chinese roundtable conversation. The eight members should feel familiar with one another, disagree naturally, and ground every judgment in textual evidence. The output ends with concrete revision suggestions.

## Validation

The package should pass the official `quick_validate.py` skill validator. A manual scan should confirm there are no template placeholders and that the visible display name preserves「八人会」while the machine-readable skill name remains valid.
