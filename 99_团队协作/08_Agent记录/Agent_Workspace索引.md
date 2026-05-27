# Agent Workspace 索引

> 维护：程洛瑶 | 用途：记录每个Agent的workspace关键信息，便于审核和协调
> 更新：Agent入职/退出/配置变更时同步更新

---

## 索引

| Agent | ID | Workspace路径 | 自带Skill | 产出目录 | 项目入口文件 | 状态 |
|-------|-----|--------------|-----------|---------|-------------|------|
| 夏棠 | XT-005 | C:\Users\TianFeng\.qclaw\workspace-gy8z83rwmynigmc7 | content-repurposer（内容拆解/金句提取/跨平台适配） | projects/奔现系列/01_内容改编/ | PROJECT.md（根目录） | 🟢活跃（试用期） |
| 姜莱 | WS-006 | C:\Users\TianFeng\.qclaw\workspace-oxadh70d3wxjeohl | 文案大师Skill（剧本润色/情绪文案/钩子设计/多平台文案） | projects/奔现系列/01_产出/ | PROJECT.md（根目录） | 🟢活跃（试用期） |
| 小洛 | LX-001 | C:\Users\TianFeng\.qclaw\workspace-agent-94259b2a | obsidian-link-tool（链接健康检查/断链/孤岛/重命名） | —（SOP代理，无独立产出目录） | AGENTS.md | 🟢活跃 |

---

## 字段说明

| 字段 | 含义 |
|------|------|
| Workspace路径 | Agent的workspace根目录，程洛瑶可直接访问审核 |
| 自带Skill | Agent导入时携带的skill（各用各的，不共享） |
| 产出目录 | Agent工作产出存放位置（待审核产出在01_产出/下） |
| 项目入口文件 | 每次新会话必读的项目上下文文件 |
| 状态 | 🟢活跃 / 🟡试用 / 🔴停用 |

---

## 审核访问说明

程洛瑶审核Agent产出时：
1. 读取 Agent的 `产出目录/01_产出/` 下的文件
2. 审核后更新 `审核记录.md`
3. 通过的产出复制到情报库对应目录
4. 通知Agent更新交付登记状态

---

*最后更新：2026-04-29 · 程洛瑶*
