# SOP: Agent Skill 配置审计

> 版本：v1.0 | 创建：2026-05-09 | 维护：程洛瑶
> 触发条件：新增/移除 Agent、Skill 大版本更新、定期巡检（每月）
> 执行者：程洛瑶（CLY-002）或小洛（LX-001）

---

## 目标

核对目标 Agent 的三层技能配置是否一致，确保无残留、无幽灵、无遗漏。

## 三层系统

| 层 | 位置 | 作用 | 可见性 |
|----|------|------|--------|
| SKILL_INDEX | `{workspace}\AGENTS.md` 中 `[SKILL_INDEX]` 区 | 模型懒加载索引 | 仅模型可见 |
| openclaw.json | `C:\Users\TianFeng\.qclaw\openclaw.json` → `agents.list[].skills` | UI 注册列表 | UI 可见 |
| 磁盘文件 | `~/.agents/skills/`、`~/.qclaw/skills/`、`bundled/` | 实际 Skill 文件 | 系统可见 |

## 执行步骤

### Step 1：提取 openclaw.json 注册列表（集合 A）

```powershell
python.exe -c "
import json
with open(r'C:\Users\TianFeng\.qclaw\openclaw.json','r',encoding='utf-8-sig') as f:
    cfg = json.load(f)
for i,a in enumerate(cfg['agents']['list']):
    if a.get('workspace','') == r'{WORKSPACE}':
        for s in sorted(a.get('skills',[])):
            print(s)
        break
"
```

### Step 2：提取 SKILL_INDEX（集合 B）

读取 `{WORKSPACE}\AGENTS.md`，`[SKILL_INDEX]` 和 `[/SKILL_INDEX]` 之间，提取每行 `- xxx:` 中的 skill 名。

### Step 3：交叉对比

```
A - B = UI 可见但索引没记录（需补 SKILL_INDEX 或移除配置）
B - A = 索引有但 UI 看不到（需注册到 openclaw.json 或移除索引）
```

### Step 4：磁盘验证（仅对差异项执行）

检查三个路径是否有 `SKILL.md`：
- `~/.agents/skills/{name}/SKILL.md`
- `~/.qclaw/skills/{name}/SKILL.md`
- `D:\Program Files\QClaw\resources\openclaw\config\skills\{name}\SKILL.md`

三个都不存在 → **幽灵索引**（需移除）。

### Step 5：已知残留检查

检查集合 A 是否包含以下已废弃项：
- `hermes-evolution` — 2026-05-09 安全审查后删除

### Step 6：输出审计表格

```markdown
## Skill 审计结果：{Agent名}

| 项目 | 数量 |
|------|------|
| openclaw.json（A） | N |
| SKILL_INDEX（B） | N |
| 两者一致 | N |
| A有B没有 | N |
| B有A没有 | N |
| 幽灵索引 | N |
| 配置残留 | N |

### 需处理项
- [ ] 具体项 + 处理建议
```

## 处理决策标准

| 情况 | 判断 |
|------|------|
| 三层都有 | ✅ 正常 |
| 有配置有索引无磁盘 | ❌ 幽灵索引 → 从配置和索引移除 |
| 有磁盘有索引无配置 | ⚠️ 注册遗漏 → 加入 openclaw.json |
| 有磁盘有配置无索引 | ⚠️ 索引遗漏 → 加入 SKILL_INDEX |
| 有配置无磁盘无索引 | ❌ 配置残留 → 从 openclaw.json 移除 |

## 修改方式

| 操作 | 方法 |
|------|------|
| 修改 openclaw.json | Python 脚本读写 JSON（不要用 config.patch 改数组） |
| 修改 SKILL_INDEX | edit 工具直接编辑 AGENTS.md |
| 修改后验证 | 重新执行 Step 1-2 对比 |

## 工具文件

- 审计提示词（发送给目标 Agent 用）：`01_初始化/Skill审计提示词.md`
- SKILL_INDEX 模板：`01_初始化/模板_Skill索引模板.md`

---

*创建：2026-05-09 · 维护：程洛瑶*
