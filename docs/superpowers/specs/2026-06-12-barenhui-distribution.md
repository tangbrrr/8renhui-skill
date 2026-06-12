# 八人会跨工具分发规格

## 目标

让 `barenhui` skill 可以在主流 agentic coding 工具中分发和使用，第一阶段支持 Codex、Claude Code、Cursor 和 OpenCode，同时保持「八人会」圆桌批评工作流只有一份权威行为源。

这个项目应该易于维护：成员卡、输出协议、触发语义和安全边界不应该在多个平台适配文件之间逐渐漂移。

## 当前状态

仓库当前已经包含一个以 `skills/barenhui` 为 canonical source 的跨工具分发结构：

- `skills/barenhui/`：权威 skill、成员卡、输出协议和 Codex UI 元数据。
- `.agents/skills/barenhui/`：Codex 仓库级 skill，由同步脚本生成。
- `.claude/skills/barenhui/`：Claude Code 项目级 skill，由同步脚本生成。
- `.cursor/rules/barenhui.mdc`：Cursor 项目 rule，指向 canonical source。
- `.opencode/agents/barenhui.md` 和 `AGENTS.md`：OpenCode 与通用 agent 入口。
- `plugin/barenhui/`：Codex plugin package，包含 `.codex-plugin/plugin.json` 和同步后的 skill 内容。
- `tests/behavior/`：行为压力用例，用来审查材料不足、不要编造、改写边界、剧透和高风险文本等关键边界。

维护者只应手动修改 `skills/barenhui`，再运行 `scripts/sync-adapters.sh` 同步精确副本。提交前运行 `scripts/validate.sh`，它会检查结构、漂移、开源元数据和行为压力用例。

## 用户

- Codex 用户：希望在当前仓库中通过 `$barenhui` 或隐式触发使用八人会。
- Claude Code 用户：希望通过 `.claude/skills` 获得 `/barenhui` 或 skill 自动触发。
- Cursor 用户：希望通过 `.cursor/rules` 或 `AGENTS.md` 获得项目规则。
- OpenCode 用户：希望通过 `AGENTS.md`、可选的 `.opencode/agents`，或 Claude Code 兼容路径使用该能力。
- 维护者：希望只更新一次八人会内容，而不是手动同步四份逐渐分叉的说明。

## 需求

### 功能需求

1. 保留现有八人会行为：
   - 默认使用中文。
   - 使用八位固定成员。
   - 输出圆桌对话。
   - 所有判断都落到具体文本证据。
   - 默认只给修改建议，不整篇改写，除非用户明确要求。
2. 提供一个 canonical skill source，用来存放完整工作流和引用资料。
3. 提供以下平台适配：
   - Codex 仓库级 skill。
   - Codex 可安装 plugin。
   - Claude Code 项目级 skill。
   - Cursor 项目 rule。
   - OpenCode 项目说明和可选 agent。
4. 为每个支持工具提供清晰安装说明。
5. 适配文件保持轻量：它们应指向或由 canonical source 生成，而不是完整重写一遍 skill。
6. 支持从公开 GitHub 仓库 `tangbrrr/8renhui-skill` 分发。

### 非功能需求

1. 尽量减少重复的指令文本。
2. 保持每个目标工具的文件格式有效。
3. 优先使用普通 Markdown、YAML 和 JSON，让仓库易于检查。
4. 不引入会改变八人会文学批评声腔的工具专属行为。
5. 可以通过本地命令验证分发结构。

## 非目标

- 不构建 MCP server。
- 不增加托管服务。
- 除非包装或验证确实需要，不增加外部运行时依赖。
- 第一阶段不发布到任何公共 marketplace。
- 本次分发改造不重写八人会成员设定或批评协议。

## 建议仓库结构

使用 `skills/barenhui` 作为 canonical source，再从它生成或复制各平台适配层：

```text
8renhui-skill/
├── skills/barenhui/
│   ├── SKILL.md
│   ├── references/
│   │   ├── members.md
│   │   └── output-protocol.md
│   └── agents/
│       └── openai.yaml
├── .agents/skills/barenhui/
├── .claude/skills/barenhui/
├── .cursor/rules/barenhui.mdc
├── .opencode/agents/barenhui.md
├── AGENTS.md
├── plugin/barenhui/
│   ├── .codex-plugin/plugin.json
│   └── skills/barenhui/
├── scripts/
│   ├── sync-adapters.sh
│   └── validate.sh
└── README.md
```

第一版实现可以使用复制文件而不是符号链接，因为复制文件在 GitHub、zip 下载和跨工具使用时更可预测。同步脚本负责防止内容漂移。

## 平台规格

### Codex 仓库级 Skill

保留 `.agents/skills/barenhui`，让用户在打开此仓库时无需安装即可被 Codex 检测到。这是贡献者在本仓库内工作的最佳零安装体验。

适配规则：

- 内容应与 `skills/barenhui` 保持一致。
- `agents/openai.yaml` 保留显示名 `八人会`。
- 支持 `$barenhui` 显式调用，也支持 `八人会`、`barenhui` 等隐式触发词。

### Codex Plugin

新增一个可安装 plugin 包，用于超出本仓库范围的复用分发。

最小 manifest：

```json
{
  "name": "barenhui",
  "version": "0.1.0",
  "description": "八位固定成员围读文本，给出温柔但锋利的修改建议",
  "skills": "./skills/"
}
```

plugin 应打包同一份 `skills/barenhui` 内容。后续可以再增加 marketplace 文件，用于本地测试或团队分发。

### Claude Code

新增 `.claude/skills/barenhui/SKILL.md` 和引用文件。Claude Code 应将它暴露为 `/barenhui`，并允许根据描述自动触发。

适配规则：

- 尽量使用与 canonical source 相同的 `SKILL.md` 内容。
- 避免加入未经确认的 Codex 专属 metadata 字段。
- 引用文件与 `SKILL.md` 放在相邻目录中，便于 Claude Code 按需读取。

### Cursor

新增 `.cursor/rules/barenhui.mdc` 作为项目 rule。Cursor rule 不应重复完整 skill，而应说明何时使用八人会，以及要读取哪个 canonical instruction。

预期行为：

- 当用户请求八人会、barenhui、文学圆桌批评或文本修改讨论时智能应用。
- 指示 agent 在输出批评前读取 `skills/barenhui/SKILL.md` 及其引用文件。
- 保留默认中文输出和默认不整篇改写的边界。

### OpenCode

新增 `AGENTS.md` 作为广泛兼容入口，并新增 `.opencode/agents/barenhui.md` 作为聚焦 agent 适配。

预期行为：

- `AGENTS.md` 简要说明仓库用途，并指向 `skills/barenhui/SKILL.md`。
- OpenCode agent 专注八人会批评，并引用 canonical files。
- 如果用户将 skill 安装在 `.claude/skills` 下，OpenCode 也可以通过 Claude Code 兼容能力受益。

## README 需求

README 应包含：

1. 八人会是什么。
2. 快速使用示例：
   - Codex：`$barenhui ...`
   - Claude Code：`/barenhui ...`
   - Cursor：在安装 rule 的仓库中请求八人会。
   - OpenCode：使用 `barenhui` agent，或在带有 `AGENTS.md` 的仓库中直接请求。
3. 各平台安装章节：
   - clone 仓库并原地使用。
   - 将项目适配层复制到另一个仓库。
   - 安装 Codex plugin。
   - 安装 Claude Code skill。
4. 维护说明：
   - 先编辑 `skills/barenhui`。
   - 运行同步脚本。
   - 运行验证脚本。

## 验证

验证应覆盖：

1. canonical、Codex、Claude 和 plugin 位置都存在 skill 文件。
2. 每个 `SKILL.md` 都包含必需 frontmatter 字段。
3. `SKILL.md` 中引用的文件都可以解析。
4. 需要精确同步的适配副本与 canonical source 一致。
5. Cursor 和 OpenCode 适配文件存在，并提到 canonical skill path。
6. 不存在 `TODO`、`TBD` 或 `[TODO]` 等占位标记。

建议命令：

```bash
scripts/validate.sh
```

## 已作决定

1. 适配层使用复制文件，不使用符号链接，保证 GitHub、zip 下载和跨工具复制时行为稳定。
2. 第一版提供 Codex plugin package，但不内置公共 marketplace 文件。
3. 保留 `.agents/skills/barenhui` 作为仓库级 Codex 入口，同时将 `skills/barenhui` 作为唯一 canonical source。
4. 加入 `tests/behavior/` 行为压力用例，用于回归审查；README 提供短输出样例。

## 建议

使用 `skills/barenhui` 作为 canonical source，并从它生成所有工具专属适配层。这样项目既保持干净的开放 Agent Skills 形态，也能支持各工具的原生约定。

第一版建议交付：

1. canonical `skills/barenhui`。
2. 同步后的 Codex 和 Claude skill 目录。
3. Cursor `.mdc` rule。
4. OpenCode `AGENTS.md` 和聚焦 agent。
5. Codex plugin package。
6. README、同步脚本和验证脚本。
