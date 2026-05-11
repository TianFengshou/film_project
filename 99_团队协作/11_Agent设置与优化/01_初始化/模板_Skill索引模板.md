# 模板_Skill索引模板

> 用途：新 Agent 创建 SKILL_INDEX 时的标准格式模板
> 复制本文件到目标 AGENTS.md 的 `[SKILL_INDEX]` 区域，按需修改

---

## 格式规范

每行一条，格式固定：

```
- skill名: 一句话描述 | 来源路径
```

### 来源路径写法

| 来源 | 写法 |
|------|------|
| OpenClaw 内置 Skill | `内置Skill` |
| OpenClaw MCP 工具 | `内置MCP工具` |
| ~/.agents/skills/ 安装 | `~/.agents/skills/{skill名}` |
| ~/.qclaw/skills/ 安装 | `~/.qclaw/skills/{skill名}` |
| bundled Skill | `{bundled_skill_dir}\{skill名}` |

### SKILL_INDEX 区块模板

```markdown
[SKILL_INDEX]

## 系统基础（必读）
- qclaw-rules: 系统基础运行规则 | 内置Skill
- qclaw-env: 环境检测与依赖管理 | 内置Skill
- qclaw-text-file: 跨平台文本写入/编码适配 | 内置Skill
- qclaw-cron-skill: 定时任务/cron/提醒管理 | 内置Skill
- find-skills: 技能发现与安装/搜索SkillHub | 内置Skill
- skill-vetter: 安装前安全审查 | 内置Skill

## 文件与文档
- pdf: PDF读取/合并/拆分/OCR | 内置Skill
- docx: Word文档创建/编辑/格式 | 内置Skill
- xlsx: Excel表格处理/公式/图表 | 内置Skill
- file-skill: 桌面/目录智能整理/按类型语义归类 | 内置Skill

## 信息获取
- online-search: 联网搜索/实时信息获取 | 内置MCP工具

## 自进化
- self-improving: 分层记忆/心跳自检/衰减归档/教训沉淀 | 内置Skill

## （按角色添加专业技能）
## 编剧类示例：
- hook-writing: 短视频钩子/标题公式/封面文案/3秒法则 | ~/.agents/skills/hook-writing
- character-design: 角色设计/人设构建/台词风格/记忆钩子 | ~/.agents/skills/character-design

[/SKILL_INDEX]
```

### 注意事项

1. **不要复制完整 Skill 代码** — 只存索引行，触发时懒加载
2. **按类别分组** — 用 `## 小标题` 分隔，方便扫读
3. **描述要精简** — 一句话，用斜杠分隔核心能力点
4. **来源路径要准确** — 模型依赖路径定位 SKILL.md，错了就加载失败
5. **废弃 Skill 立即移除** — 不要留着注释或标记删除

---

*创建：2026-05-09 · 维护：程洛瑶*
