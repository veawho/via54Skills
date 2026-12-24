<!-- via54Lab-brand-header:start -->
<div align="center">
  <img src="./assets/via54-icon-128.png?v=62" alt="via54Skills" width="64" height="64" />
  <br/>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/via54lab-mark-dark.svg?v=71" />
    <img src="./assets/via54lab-mark.svg?v=71" alt="54" height="36" />
  </picture>
  <p><strong>via54Skills</strong></p>
</div>
<!-- via54Lab-brand-header:end -->

# via54Skills

> **语言 / Language**: **中文（默认）** · [English →](README.en.md)

面向 Hermes Agent、Claude Code、OpenClaw、OpenCode、Codex CLI 与 Gemini CLI 的跨工具通用 Agent Skills 单一真相源（SSOT），遵循 **AAIF / agentskills.io** 渐进披露标准。

## 核心规范（v2.0）

- **统一目录**：全部技能严格位于 `skills/<slug>/SKILL.md`（辅以按需加载的 `references/` 与 `scripts/`），禁止仓库根目录散落技能。
- **命名规范**：统一采用 `via54-<domain>-<action>` 小写 kebab-case（正则 `^[a-z0-9]+(-[a-z0-9]+)*$`，≤64 字符）。
- **渐进披露**：每个 `SKILL.md` ≤250 行，必含 `## When to Use` 与 `## When NOT to Use` 互斥边界；重表格与事故案例拆入 `references/`。
- **契约与 OpSec 闸门**：[`skills/registry.json`](skills/registry.json) 定义 14 个技能的正负触发用例与互斥仲裁规则；CI 强制运行 `python3 scripts/validate_skills.py` 与 `--scan-dist`，拦截内网 IP/CIDR、tailnet/mDNS 域名、个人绝对路径与常见密钥前缀。

## 14 个标准技能总览

| Skill | 版本 | 核心能力 |
|---|---|---|
| [`via54-askpass`](skills/via54-askpass/SKILL.md) | `v1.3.0` | 跨平台唯一凭据与确认弹窗 |
| [`via54-medit`](skills/via54-medit/SKILL.md) | `v2.0.0` | 多源循证医学文献语义路由器 |
| [`via54-evidence-slide-audit`](skills/via54-evidence-slide-audit/SKILL.md) | `v1.0.0` | 文献引文应证与学术幻灯片质检 |
| [`via54-sciforge`](skills/via54-sciforge/SKILL.md) | `v1.0.0` | 自主科研编排、沙箱模拟与算法进化 |
| [`via54-socialroi`](skills/via54-socialroi/SKILL.md) | `v4.0.0` | 全渠道社媒 ROI 精算与 GEO 声量评估 |
| [`via54-prompt-generation`](skills/via54-prompt-generation/SKILL.md) | `v3.1.0` | 17 平台 AI 绘图与视频提示词引擎 |
| [`via54-feishu`](skills/via54-feishu/SKILL.md) | `v2.0.0` | 飞书/Lark 机器人集成、群归档与排障 |
| [`via54-hermes-pitfalls`](skills/via54-hermes-pitfalls/SKILL.md) | `v2.0.0` | Hermes Agent 静默故障与排障手册 |
| [`via54-runtime-consolidation`](skills/via54-runtime-consolidation/SKILL.md) | `v2.0.0` | Python 运行时收敛与 Go 重写决策 |
| [`via54-os-binary-ops`](skills/via54-os-binary-ops/SKILL.md) | `v2.0.0` | 跨平台原生二进制部署与零弹窗守护运维 |
| [`via54-sovereign-mesh`](skills/via54-sovereign-mesh/SKILL.md) | `v1.0.0` | 多节点主权 AI Mesh 与负载均衡路由 |
| [`via54-brand-pipeline`](skills/via54-brand-pipeline/SKILL.md) | `v1.0.0` | 单一矢量源品牌资产与多端 UI 规范 |
| [`via54-git-sovereignty`](skills/via54-git-sovereignty/SKILL.md) | `v1.0.0` | 双端 Git 隐私隔离、安全审计与锁文件治理 |
| [`via54-nas-dsm-ops`](skills/via54-nas-dsm-ops/SKILL.md) | `v1.0.0` | 群晖 DSM 服务托管、反代与单页 Portal 运维 |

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

## License

MIT
