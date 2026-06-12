# 8renhui-skill

这个仓库维护「八人会」agent skill：八位固定成员围读文本，给出温柔但锋利的圆桌批评和修改建议。

## Canonical Source

主要行为源是 `skills/barenhui/SKILL.md`。在处理八人会、barenhui、文学圆桌批评、文本围读或修改建议相关任务前，先读取该文件，并按其中要求读取：

- `skills/barenhui/references/members.md`
- `skills/barenhui/references/output-protocol.md`

## Maintenance

- 先修改 `skills/barenhui`。
- 修改后运行 `scripts/sync-adapters.sh` 同步各平台适配。
- 交付前运行 `scripts/validate.sh`。
- 不要只修改 `.agents`、`.claude` 或 plugin 内的副本，否则内容会漂移。
