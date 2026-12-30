<!-- via54-gh-hero:start -->
# via54Skills

> 17 个可直接用的 Agent Skills 单一真相源——写一次技能，Hermes、Claude Code、OpenClaw、OpenCode、Codex CLI、Gemini CLI 全部通用。

**核心能力**

- 统一目录与命名：技能只放在 `skills/<slug>/SKILL.md`，命名强制 `via54-<domain>-<action>` kebab-case（≤64 字符）
- 渐进披露：单个 `SKILL.md` ≤250 行，必须写清 `## When to Use` 与 `## When NOT to Use` 互斥边界，重表格拆进 `references/`
- CI 闸门：`skills/registry.json` 定义 17 个技能的正负触发用例与仲裁规则，`scripts/validate_skills.py` 拦截内网 IP/CIDR、个人绝对路径与常见密钥前缀
- 一键分发：`scripts/sync_skills.py` 按目标客户端复制安装，VitePress 双语文档站可本地构建

**快速开始**

```bash
python3 scripts/validate_skills.py
python3 scripts/sync_skills.py --target claude --mode copy --dry-run
```

文档索引：[llms.txt](./llms.txt) · 完整说明见下方原有章节。
<!-- via54-gh-hero:end -->

<!-- via54Lab-brand-header:start -->
<div align="center">
  <img src="./assets/via54-icon-128.png?v=70" alt="via54Skills" width="64" height="64" />
  <br/>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/via54lab-mark-dark.svg?v=71" />
    <img src="./assets/via54lab-mark.svg?v=71" alt="54" height="36" />
  </picture>
  <p><strong>via54Skills</strong></p>
</div>
<!-- via54Lab-brand-header:end -->

<!-- via54Lab-growth-cta:start -->
<p align="center">
  <a href="https://via54.net/index/plugin-via54skills.html"><strong>🚀 技能包指南</strong></a> · 
  <a href="https://via54.net/index/blog/sovereign-5-node-ai-mesh-askpass-aaif-skills.html"><strong>📖 AAIF 治理文</strong></a> · 
  <a href="https://via54.net/mcp"><strong>🔌 MCP Index</strong></a> · 
  <a href="https://via54.net/index/services.html?utm_source=github&utm_medium=readme&utm_campaign=via54Skills"><strong>🛠️ 私有化部署 / 定制开发评估（30秒测算）</strong></a>
</p>
<p align="center"><sub>Want this running behind your firewall in 2–4 weeks? — <a href="https://via54.net/index/services.html?utm_source=github&utm_medium=readme&utm_campaign=via54Skills">get a 30s estimate &amp; full source code delivery on via54.net</a>.</sub></p>
<!-- via54Lab-growth-cta:end -->

<!-- via54Lab-tagline:start -->
> **写一次技能，所有 AI 助手立刻通用。**
>
> *Teach one skill once. Run 17 proven playbooks on every AI client.*
<!-- via54Lab-tagline:end -->


> **语言 / Language**: **中文（默认）** · [English →](README.en.md)

面向 Hermes Agent、Claude Code、OpenClaw、OpenCode、Codex CLI 与 Gemini CLI 的跨工具通用 Agent Skills 单一真相源（SSOT），遵循 **AAIF / agentskills.io** 渐进披露标准。

## 核心规范（v2.0）

- **统一目录**：全部技能严格位于 `skills/<slug>/SKILL.md`（辅以按需加载的 `references/` 与 `scripts/`），禁止仓库根目录散落技能。
- **命名规范**：统一采用 `via54-<domain>-<action>` 小写 kebab-case（正则 `^[a-z0-9]+(-[a-z0-9]+)*$`，≤64 字符）。
- **渐进披露**：每个 `SKILL.md` ≤250 行，必含 `## When to Use` 与 `## When NOT to Use` 互斥边界；重表格与事故案例拆入 `references/`。
- **契约与 OpSec 闸门**：[`skills/registry.json`](skills/registry.json) 定义 17 个技能的正负触发用例与互斥仲裁规则；CI 强制运行 `python3 scripts/validate_skills.py` 与 `--scan-dist`，拦截内网 IP/CIDR、tailnet/mDNS 域名、个人绝对路径与常见密钥前缀。

## 17 个标准技能总览（一键访问）

| Skill | 一句话说明（大白话） | 一键访问 |
|---|---|---|
| `via54-askpass` | 任何 AI 或终端要输密码、API Key、验证码时，只弹这一个安全窗口，绝不把秘密发到聊天框里。 | [查看 Skill](skills/via54-askpass/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-askpass) |
| `via54-medit` | 提一个临床医学问题，自动同时查 PubMed、OpenAlex 等医学文献库，去重整理并给出证据可信度评级。 | [查看 Skill](skills/via54-medit/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-medit) |
| `via54-evidence-slide-audit` | 把 PPT 里的数据和引文逐条跟原版 PDF 论文核对、标出原文高亮，并给幻灯片排版打分防重叠。 | [查看 Skill](skills/via54-evidence-slide-audit/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-evidence-slide-audit) |
| `via54-sciforge` | 一条龙跑科研：自动查文献、在安全沙箱里跑模拟实验和统计检验、进化优化算法并生成科研报告。 | [查看 Skill](skills/via54-sciforge/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-sciforge) |
| `via54-socialroi` | 投小红书/抖音/B站/海外社媒之前先算账，预测搜索增长、电商进店销量、AI 推荐占比和投产比。 | [查看 Skill](skills/via54-socialroi/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-socialroi) |
| `via54-prompt-generation` | 把中文想法或参考图拆解成适配 17 个主流 AI 绘图/视频平台的专业英文提示词和分镜。 | [查看 Skill](skills/via54-prompt-generation/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-prompt-generation) |
| `via54-feishu` | 把各类 AI 助手接入飞书机器人（长连接/防重复消息），以及把飞书群聊记录和附件自动归档到本地。 | [查看 Skill](skills/via54-feishu/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-feishu) |
| `via54-hermes-pitfalls` | Hermes Agent 出现“看着在跑其实没反应”、数据库锁死或频道断联时的实操排障急救手册。 | [查看 Skill](skills/via54-hermes-pitfalls/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-hermes-pitfalls) |
| `via54-runtime-consolidation` | 电脑里 Python 环境和后台服务装重了、占内存时，帮你判断该合并虚拟环境还是直接用 Go 重写成单个程序。 | [查看 Skill](skills/via54-runtime-consolidation/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-runtime-consolidation) |
| `via54-os-binary-ops` | 解决三大系统装工具的烦心事：Windows 计划任务老弹黑框（改零弹窗）、macOS 拦未公证程序、Linux 服务自启配置。 | [查看 Skill](skills/via54-os-binary-ops/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-os-binary-ops) |
| `via54-sovereign-mesh` | 把手头的电脑、笔记本、NAS 和云服务器连成一张私密网络，让不同 AI 任务按负载自动分派给最合适的机器。 | [查看 Skill](skills/via54-sovereign-mesh/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-sovereign-mesh) |
| `via54-brand-pipeline` | 用一份矢量源文件一键生成所有网站和桌面软件的图标/Logo，统一深浅色显示并彻底杜绝“顶栏双 Logo”。 | [查看 Skill](skills/via54-brand-pipeline/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-brand-pipeline) |
| `via54-git-sovereignty` | 一套代码同时同步本地 Gitea 和 GitHub（私有仓严防误推公网），并用 `gh` 批量查漏洞、清锁文件、加防误删保护。 | [查看 Skill](skills/via54-git-sovereignty/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-git-sovereignty) |
| `via54-nas-dsm-ops` | 把常用工具和单页控制台稳稳托管到群晖 NAS 上 24 小时运行，配好反代、Docker、ffmpeg7 和定时状态看板。 | [查看 Skill](skills/via54-nas-dsm-ops/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-nas-dsm-ops) |
| `via54-webauth` | 让 AI 靠自托管 Vaultwarden 零明文盲填登录网站、隔离浏览器上下文并加密复用 Cookie，绝不把密码暴露给模型。 | [查看 Skill](skills/via54-webauth/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-webauth) |
| `via54-download` | 下载大文件、镜像包、磁力/种子/eD2K 或带登录态的附件时，自动走多线程断点续传和校验，不再傻傻用单线 `curl`。 | [查看 Skill](skills/via54-download/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-download) |
| `via54-scholabot` | 用单文件 Go 命令行一把搜学术论文、SEC 财报、OpenFDA 药物警戒报告和 DOI 开放全文，没配 API Key 也能跑出骨架。 | [查看 Skill](skills/via54-scholabot/SKILL.md) · [在线文档](https://veawho.github.io/via54Skills/zh/skills/via54-scholabot) |

> 原 `via54goport` 与 `via54merge` 已合并为 `via54-runtime-consolidation`；文档站保留兼容跳转页。

## 安装与校验

```bash
# 校验规范、触发契约与 OpSec 红线
python3 scripts/validate_skills.py

# 独立开源用户安装（via54Lab 多节点工作站统一由 via54Nexus Skills Manager 管控，请勿混用覆写）
python3 scripts/sync_skills.py --target claude --mode copy --dry-run

# 构建并扫描双语 VitePress 文档站
npm run docs:build && python3 scripts/validate_skills.py --scan-dist
```

> **设计 Token 单一真源**：文档站品牌色与 UI 变量以 `via54Brand/packages/brand-tokens`（`@via54/brand-tokens`）为准。

<!-- via54-license-policy -->
## License / 许可协议

本项目采用 **双授权（dual licensing）**，可任选其一：

- **MIT License（默认）**：OSI 认可许可证，全文见 [LICENSE](./LICENSE)。允许商业使用、修改、分发、再许可，仅需保留版权与许可声明；选择本协议不受下方排除条款约束。
- **via54Lab Source-Available Copyleft License v1.0（Anti-Claude-Code Edition）**：`LicenseRef-via54Lab-SAL-Copyleft-NoClaudeCode-1.0`，全文见 [LICENSE-SAL](./LICENSE-SAL) 与 [NOTICE](./NOTICE)。明文禁止 **Anthropic, PBC**、**Claude Code**（CLI / IDE / Cloud / SDK）及任何 Anthropic 爬虫/模型（`ClaudeBot` / `Claude-SearchBot` / `Claude-Web` / `Claude-User` / `anthropic-ai`）读取、索引、修改、提交或用于训练；违者授权立即自动终止。

除在分发或部署时明确声明采用 SAL 外，默认按 MIT 协议使用。详见 [LICENSING.md](./LICENSING.md)。