# Skill 配置审计提示词

> 程洛瑶出品 | 用途：让任意 Agent 核对自身三层技能配置一致性
> 使用方式：直接发送给目标 Agent，替换 `{WORKSPACE}` 为其 workspace 绝对路径

---

## 审计目标

核对你的三层技能配置是否一致，输出差异清单。

三层系统：
1. **SKILL_INDEX**（AGENTS.md 中 `[SKILL_INDEX]` 区）— 模型自己的懒加载索引
2. **openclaw.json** `agents.skills[]` — UI 注册列表（UI 展示的是这个）
3. **磁盘实际文件** — skill 目录下是否有 SKILL.md

## 操作步骤（按顺序执行，不要跳步）

### Step 1：提取当前 Agent 的 openclaw.json skills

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

保存输出为 **集合 A**。

### Step 2：提取 AGENTS.md SKILL_INDEX

读取 `{WORKSPACE}\AGENTS.md`，找到 `[SKILL_INDEX]` 和 `[/SKILL_INDEX]` 之间的行，每行格式为 `- skill名: 描述 | 路径`，提取 skill 名。

保存为 **集合 B**。

### Step 3：交叉对比

```
A - B = openclaw.json 有但 SKILL_INDEX 没有的（UI 可见但索引没记录）
B - A = SKILL_INDEX 有但 openclaw.json 没注册的（索引有但 UI 看不到）
A ∩ B = 两者一致的（正常）
```

### Step 4：磁盘验证（仅对 B - A 的 skill 执行）

对 B - A 中的每个 skill，检查磁盘是否有对应 SKILL.md：
- `~/.agents/skills/{skill名}/SKILL.md`
- `C:\Users\TianFeng\.qclaw\skills\{skill名}\SKILL.md`
- `D:\Program Files\QClaw\resources\openclaw\config\skills\{skill名}\SKILL.md`

如果三个路径都不存在 → 标记为 **幽灵索引**（AGENTS.md 有但磁盘没有）。

### Step 5：检查配置残留

在集合 A 中查找是否包含 `hermes-evolution`，如果有 → 标记为 **已删除残留**。

## 输出格式

```
## Skill 审计结果

| 项目 | 数量 |
|------|------|
| openclaw.json 注册（A） | N |
| SKILL_INDEX（B） | N |
| 两者一致 | N |
| A有B没有 | N |
| B有A没有 | N |
| 其中幽灵索引 | N |
| 配置残留 | N |

### 需处理项

- [ ] A有B没有：xxx（是否需要加入 SKILL_INDEX？）
- [ ] B有A没有：xxx（是否需要注册到 openclaw.json？）
- [ ] 幽灵索引：xxx（建议从 SKILL_INDEX 移除）
- [ ] 配置残留：xxx（建议从 openclaw.json 移除）
```

## 处理建议（判断标准）

- **SKILL_INDEX 是你的工作索引**：如果你确实会用到这个 skill，SKILL_INDEX 应该有
- **openclaw.json 是 UI 展示源**：你需要的 skill 应该注册，不需要的应该移除
- **磁盘不存在的 skill**：无论在哪层配置里都应该移除
- **不需要的 skill 不要留着**：减少噪音，提高准确性

## 完成后

输出审计表格 + 处理建议，**等我确认后再执行修改**。不要自行修改配置文件。
