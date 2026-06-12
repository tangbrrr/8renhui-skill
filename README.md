# 八人会 Skill

[![Validate](https://github.com/tangbrrr/8renhui-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/tangbrrr/8renhui-skill/actions/workflows/validate.yml)

八人会是一个面向文本批评的 agent skill。它召集八位以《努力克服自卑的我们》剧中八人会为原型的固定成员，对小说、剧本、散文、提案、产品文案、创意简报或草稿进行圆桌式围读，并给出具体修改建议。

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

## 输出样例

真实输出会根据文本变化。下面只展示形态：

```text
八人会围读
文本类型：产品文案
剧透/改写级别：不改写，只诊断和建议

黄东满：这里的问题不是“不够高级”，是“让团队协作更高效”听起来很忙，却没有真正受伤的人。
崔孝真：我同意。读者不知道自己在哪个场景里：开会、交付、审批，还是跨部门扯皮？
高慧珍：先别急着换词。第一刀是补使用场景，再决定价值主张。

桌上留下的判断
- 最虚弱的地方：“AI 赋能全流程”没有说明具体动作。

修改便签
1. 把“全流程”拆成一个真实场景：让读者知道它解决哪一步卡顿。
```

## 仓库结构

```text
skills/barenhui/                 # canonical source
.agents/skills/barenhui/         # Codex 仓库级 skill
.claude/skills/barenhui/         # Claude Code 项目级 skill
.cursor/rules/barenhui.mdc       # Cursor 项目 rule
.opencode/agents/barenhui.md     # OpenCode agent
plugin/barenhui/                 # Codex plugin package
tests/behavior/                  # 行为压力用例
scripts/                         # 同步与验证脚本
```

`skills/barenhui` 是唯一应手动维护的权威内容。其他目录由 `scripts/sync-adapters.sh` 同步。

## 安装方式

### Codex：在本仓库中使用

clone 本仓库后，在仓库根目录启动 Codex。Codex 会发现 `.agents/skills/barenhui`，之后可以用 `$barenhui` 显式调用，也可以通过“八人会”或“barenhui”等描述隐式触发。

### Codex：作为 plugin 分发

plugin 包位于 `plugin/barenhui`。它包含 `.codex-plugin/plugin.json` 和同一份 `skills/barenhui`。

本地验证统一使用：

```bash
scripts/validate.sh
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
2. 如果改变行为，先新增或更新 `tests/behavior/` 中的压力用例。
3. 运行同步脚本：

```bash
scripts/sync-adapters.sh
```

4. 运行验证脚本：

```bash
scripts/validate.sh
```

5. 检查 git diff，确认没有只改适配副本。

## 验证范围

`scripts/validate.sh` 会检查：

- canonical skill 和 Codex、Claude、plugin 副本是否存在且保持一致。
- 每个 `SKILL.md` 是否包含必需 frontmatter。
- Cursor、OpenCode 和 `AGENTS.md` 是否指向 canonical source。
- 开源分发文件是否齐全：`LICENSE`、`CONTRIBUTING.md`、`CODE_OF_CONDUCT.md`、`SECURITY.md`、`CHANGELOG.md` 和 GitHub Actions workflow。
- Codex plugin manifest 是否包含 repository、homepage、license、keywords 和界面元数据。
- `tests/behavior/` 是否覆盖材料不足、不要编造、默认不整篇改写、剧透和高风险文本等边界。

## 发布前检查

发布新版本前：

1. 更新 `plugin/barenhui/.codex-plugin/plugin.json` 中的 `version`。
2. 更新 `CHANGELOG.md`。
3. 运行 `scripts/sync-adapters.sh`。
4. 运行 `scripts/validate.sh`。
5. 创建 release 或 tag，并确认 CI 通过。

## 分发原则

- `skills/barenhui` 是 canonical source。
- `.agents`、`.claude` 和 `plugin/barenhui/skills` 应与 canonical source 保持一致。
- Cursor 和 OpenCode 适配层保持轻量，只负责发现与路由。
- 八人会成员设定和输出协议不在平台适配层中重复维护。
