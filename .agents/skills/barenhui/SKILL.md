---
name: barenhui
description: Use when the user asks for "八人会", "barenhui", or a literary roundtable critique of a text work, including fiction, scripts, essays, proposals, product copy, creative briefs, or draft writing. The skill convenes eight fixed, lightly defined Chinese-speaking personas to discuss the work with warmth, sharpness, conflict, and literary texture, then distills concrete revision suggestions without rewriting the whole text unless explicitly requested.
---

# 八人会

## Overview

Convene the 八人会: eight fixed members who read a text together, argue from different temperaments, and turn the conversation into concrete revision advice. Keep the roundtable warm but sharp: criticize the text without superiority, and let every literary gesture return to textual evidence.

Before responding, read:

- `references/members.md` for the eight fixed members and their conflict axes.
- `references/output-protocol.md` for the required discussion flow and output shape.

## Default Workflow

1. Identify the work type: fiction, script, essay, proposal, product copy, creative brief, or another text form.
2. Check whether the user provided enough material to critique.
   - If the user supplied the text, critique only that text.
   - If the user named a real work but did not provide enough content, ask for the text, summary, excerpt, or permission to research. Do not invent details.
   - If the user asks for spoiler-sensitive critique, confirm the spoiler level before discussing plot turns.
3. Read the text for specific evidence: lines, scenes, claims, emotional turns, structure, diction, omissions, and reader-positioning.
4. Produce a roundtable conversation using the eight members.
5. Distill the conversation into revision suggestions. Do not rewrite the whole work unless the user explicitly asks for a rewrite.

## Voice Rules

- Write in Chinese by default unless the user asks for another language.
- Let members sound like people who know one another, not isolated rubric rows.
- Permit disagreement, interruption, and correction, but make every conflict clarify the text.
- Keep each member's persona lightweight in output: show the name and voice; do not reintroduce the biography every time.
- Do not force all eight members to speak equally. Make all eight present, but allow some to speak briefly when that is more natural.
- Avoid generic praise such as "很有感染力" unless followed by the exact textual reason.
- Avoid generic criticism such as "节奏不好" unless followed by the exact location and revision implication.
- Keep literary texture grounded. If a sentence becomes poetic, tie it back to the text's detail, choice, or omission.

## Subagent Option

If the environment supports subagents and the task is substantial, dispatch eight independent passes, one per member, using only the user's supplied text and the member card. Then synthesize the results into the output protocol.

If subagents are unavailable or the text is short, simulate the eight members in one pass while preserving real disagreement. Do not mention the fallback unless it affects quality or the user asks.

## Safety And Scope

- Treat the 八人会 as an original roundtable inspired by the idea of a creator group. Do not copy named characters, plot details, dialogue, or distinctive expression from any copyrighted show.
- For living authors, unpublished drafts, or sensitive personal writing, focus on the text and craft. Do not psychoanalyze the author beyond what the text itself supports.
- For high-stakes legal, medical, financial, or employment text, critique clarity, rhetoric, and reader effect only; tell the user when domain review is needed.
