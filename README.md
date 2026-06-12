# 八人会 Skill

八人会是一个面向文本批评的 agent skill。它召集八位固定但轻设定的中文讨论者，对小说、剧本、散文、提案、产品文案、创意简报或草稿进行圆桌式围读，并给出具体修改建议。

默认输出中文。除非用户明确要求，八人会只诊断和建议，不整篇改写。

## 快速使用

Codex：

```text
$barenhui 请围读这段小说开头，并给出修改建议：...
```

Claude Code：

```text
/barenhui 请围读这段产品文案：...
```

Cursor：

```text
请用八人会围读这段草稿，并指出最该改的地方：...
```

OpenCode：

```text
@barenhui 请深读这段散文：...
```

## 仓库结构

```text
skills/barenhui/                 # canonical source
.agents/skills/barenhui/         # Codex 仓库级 skill
.claude/skills/barenhui/         # Claude Code 项目级 skill
.cursor/rules/barenhui.mdc       # Cursor 项目 rule
.opencode/agents/barenhui.md     # OpenCode agent
plugin/barenhui/                 # Codex plugin package
```

`skills/barenhui` 是唯一应手动维护的权威内容。其他目录由 `scripts/sync-adapters.sh` 同步。

## 安装方式

### Codex：在本仓库中使用

clone 本仓库后，在仓库根目录启动 Codex。Codex 会发现 `.agents/skills/barenhui`，之后可以用 `$barenhui` 显式调用，也可以通过“八人会”或“barenhui”等描述隐式触发。

### Codex：作为 plugin 分发

plugin 包位于 `plugin/barenhui`。它包含 `.codex-plugin/plugin.json` 和同一份 `skills/barenhui`。

本地验证：

```bash
python3 /Users/ltm/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py plugin/barenhui
```

如果要把它加入某个 Codex marketplace，可将 `plugin/barenhui` 作为 plugin source，并按 Codex marketplace 规则配置。

### Claude Code

将 `.claude/skills/barenhui` 复制到目标项目的 `.claude/skills/barenhui`。在 Claude Code 中使用：

```text
/barenhui <你的文本>
```

Claude Code 也可以根据 skill 描述自动触发。

### Cursor

将 `.cursor/rules/barenhui.mdc` 和 `skills/barenhui` 复制到目标项目。之后在 Cursor 中直接要求“八人会”围读文本即可。

### OpenCode

将 `AGENTS.md`、`.opencode/agents/barenhui.md` 和 `skills/barenhui` 复制到目标项目。之后可通过 `@barenhui` 调用，或直接在项目中请求八人会。

## 维护流程

1. 修改 `skills/barenhui`。
2. 运行同步脚本：

```bash
scripts/sync-adapters.sh
```

3. 运行验证脚本：

```bash
scripts/validate.sh
```

4. 检查 git diff，确认没有只改适配副本。

## 分发原则

- `skills/barenhui` 是 canonical source。
- `.agents`、`.claude` 和 `plugin/barenhui/skills` 应与 canonical source 保持一致。
- Cursor 和 OpenCode 适配层保持轻量，只负责发现与路由。
- 八人会成员设定和输出协议不在平台适配层中重复维护。
