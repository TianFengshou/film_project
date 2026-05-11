# 2026-05-09 Hermes-Evolution 安全审查与清理

> 执行：程洛瑶 | 日期：2026-05-09
> 根因：用户要求审查 SkillHub 上的 hermes-evolution 技能

---

## 背景

用户发现 SkillHub 上有 `hermes-evolution`（AutoClaw 封装），要求评估是否可用。

## 审查结论：⛔ 不建议安装

### 高风险（3项）

| 风险 | 详情 |
|------|------|
| 飞书群 ID 硬编码 | `sensen-feishu-notifier.js` 硬编码了 `oc_589bdc6838e4b0a66ae088918ae29aab`，不知属于谁 |
| Agent 路径硬编码 | `sensen-spawner.js` 硬编码了 `E:\OpenClaw\agents\*`，与实际环境不匹配 |
| 代码写入 | `auto-skill-generator` 可自动生成并写入 Skill 文件，无沙箱隔离 |

### 中风险（3项）

| 风险 | 详情 |
|------|------|
| HTTP 明文 | 部分 API 调用未强制 HTTPS |
| 无沙箱 | child_process.spawn 无路径白名单 |
| 记忆系统冲突 | frozen-memory / fts-indexer 与 OpenClaw 原生 LCM 重叠 |

### 架构不匹配

- 60%+ 功能与 OpenClaw 原生重复（记忆、搜索、定时、协作）
- 是独立框架封装，不是 Skill，强行装入会导致双层管理混乱
- 场景围绕"苍苍子森"的 HR/小说业务，与奔现项目无关

## 执行清理

1. 删除技能目录 `C:\Users\TianFeng\.qclaw\skills\hermes-evolution\`
2. 从 openclaw.json 移除注册项
3. 经验教训：第三方 Skill 安装前必须做代码安全审查（用 skill-vetter）

---

*记录：2026-05-09 · 程洛瑶*
