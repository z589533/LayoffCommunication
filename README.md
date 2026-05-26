# LayoffCommunication

面向**中国大陆**劳动者的离职 / 裁员协商 **Agent Skill**（兼容 **Cursor** 与 **Claude Code**）：证据清单、N / N+1 / 2N 测算思路、谈判话术，以及**一键维权函、小作文、劳动仲裁申请书**；支持从**飞书 Lark** 导出内容中自动筛有利证据。

> **免责声明**：本项目提供信息与文书模板，**不构成法律意见**。重大事项请咨询当地律师或拨打 **12333**。

---

## 功能一览

| 能力 | 说明 |
|------|------|
| 场景判断 | 协商解除、违法解除、经济性裁员等决策树 |
| 证据清单 | 劳动合同、工资流水、社保、沟通记录等 |
| 一键维权 | 劳动监察投诉书 + 仲裁前催告函 |
| 一键小作文 | 致 HR / 公司的协商长文（邮件 / 飞书） |
| 一键起诉 | 劳动仲裁申请书全文模板 |
| 飞书采集 | 导出会话 / 文档 → 关键词扫描 → 证据分析报告 |
| 可选 API | `feishu_fetch.py` 通过开放平台拉取会话（需自建应用） |

### 触发词示例（Cursor / Claude Code 通用）

安装后对 Agent 说：

- `一键维权` / `一键小作文` / `一键起诉` / `一键全套`
- `采集飞书` / `采集lark`
- `裁员` `N+1` `劳动仲裁` `协商解除` 等

在 **Claude Code** 中也可输入斜杠命令 **`/china-labor-separation`** 显式加载本 Skill（目录名须为 `china-labor-separation`）。

---

## 安装与使用（Claude Code）

[Claude Code](https://code.claude.com/) 是 Anthropic 的终端 AI 编程助手，与本仓库使用相同的 `SKILL.md` 开放标准。官方说明见 [Extend Claude with skills](https://code.claude.com/docs/en/skills)。

### 1. 安装 Claude Code

任选一种方式（摘自 [Quickstart](https://code.claude.com/docs/en/quickstart)）：

**Windows（PowerShell，推荐）**

```powershell
irm https://claude.ai/install.ps1 | iex
```

或使用 WinGet：

```powershell
winget install Anthropic.ClaudeCode
```

**macOS / Linux / WSL**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Homebrew（macOS）**

```bash
brew install --cask claude-code
```

安装后验证：

```bash
claude --version
```

### 2. 登录账号

首次运行会引导浏览器登录（Pro / Max / Team / Enterprise 或 Console 等）：

```bash
claude
```

会话内切换账号：`/login`。详见 [Quickstart · Step 2](https://code.claude.com/docs/en/quickstart)。

### 3. 安装本 Skill

克隆仓库后，将**整个目录**放到 Claude Code 的 **personal skills** 路径，且文件夹名必须为 **`china-labor-separation`**（与 `SKILL.md` 里 `name: china-labor-separation` 一致）：

| 系统 | 路径 |
|------|------|
| Windows | `%USERPROFILE%\.claude\skills\china-labor-separation\` |
| macOS / Linux | `~/.claude/skills/china-labor-separation/` |

**一键克隆示例（Windows PowerShell）**

```powershell
git clone https://github.com/z589533/LayoffCommunication.git "$env:USERPROFILE\.claude\skills\china-labor-separation"
```

**一键克隆示例（macOS / Linux）**

```bash
git clone https://github.com/z589533/LayoffCommunication.git ~/.claude/skills/china-labor-separation
```

**仅当前项目可用**：把本仓库复制到项目内：

```text
你的项目/.claude/skills/china-labor-separation/
```

Claude Code 会**自动发现** Skill，一般**无需重启**；若新建了 `~/.claude/skills` 目录，建议重新打开一次 `claude` 会话。详见官方 [Live change detection](https://code.claude.com/docs/en/skills#live-change-detection)。

### 4. 在 Claude Code 里使用

进入任意目录启动：

```bash
cd /path/to/your/project
claude
```

| 用法 | 示例 |
|------|------|
| **自动匹配** | 根据 `SKILL.md` 的 `description`，说「我被裁员了，帮我一键小作文」 |
| **斜杠调用** | `/china-labor-separation` 然后输入具体需求 |
| **查看全部 Skill** | 输入 `/` 浏览命令与 Skill 列表 |
| **一次性任务** | `claude "读取 lark_export 并运行证据分析脚本"` |
| **继续上次对话** | `claude -c` |

**推荐工作流**

1. 在 Skill 目录或已克隆的项目里：`cp user-profile.template.yaml profile.yaml` 并填写  
2. 飞书记录放入 `lark_export/`，在 Claude Code 中说：`采集飞书`（或让 Claude 执行 `python scripts/lark_evidence.py --dir ./lark_export`）  
3. 说 `一键小作文` / `一键起诉` / `一键维权`  

**权限提示**：生成文书、运行脚本时 Claude Code 会询问是否执行命令或读写文件，请按提示批准（或先用只读问题试跑）。

### 5. 与 Cursor 同时安装

本仓库可同时存在于：

- `~/.cursor/skills/china-labor-separation/`
- `~/.claude/skills/china-labor-separation/`

两处内容保持一致即可（可用同一条 `git clone` 目标路径，或在一边 `git pull` 后复制到另一边）。

---

## 安装与使用（Cursor）

### 方式一：克隆为个人 Skill（推荐）

```bash
git clone https://github.com/z589533/LayoffCommunication.git
```

将仓库目录放到 Cursor 个人 skills 路径，文件夹名为 **`china-labor-separation`**：

| 系统 | 路径 |
|------|------|
| Windows | `%USERPROFILE%\.cursor\skills\china-labor-separation\` |
| macOS / Linux | `~/.cursor/skills/china-labor-separation/` |

**Windows 示例**

```powershell
git clone https://github.com/z589533/LayoffCommunication.git "$env:USERPROFILE\.cursor\skills\china-labor-separation"
```

### 方式二：项目内 Skill

```text
你的项目/.cursor/skills/china-labor-separation/
```

在 Cursor Agent 对话中直接使用上文「触发词示例」即可。

---

## 快速开始

1. **填写档案**（一次性）

   ```bash
   cp user-profile.template.yaml profile.yaml
   ```

   编辑 `profile.yaml`：入职日、公司全称、工资、诉求等。  
   **`profile.yaml` 已在 `.gitignore` 中，请勿提交到 GitHub。**

2. **导出飞书证据**（账号关闭前尽量完成）

   - 将 HR 单聊、裁员相关群聊复制为 `.txt` / `.md`，或按 [lark-collect.md](lark-collect.md) 操作  
   - 放入 `lark_export/` 目录

3. **扫描证据**

   ```bash
   pip install -r scripts/requirements.txt   # 仅 API 拉取需要 requests
   python scripts/lark_evidence.py --dir ./lark_export
   ```

   生成 `lark_export/_evidence_report.md`

4. **在 Cursor 或 Claude Code 中说**

   ```text
   采集飞书
   一键小作文
   ```

   Agent 会按 `SKILL.md` 流程填充 [one-click.md](one-click.md) 中的模板。Claude Code 用户也可先输入 `/china-labor-separation`。

---

## 仓库结构

```text
LayoffCommunication/
├── SKILL.md                 # Skill 主入口（Cursor / Claude Code 通用）
├── README.md
├── one-click.md             # 一键维权 / 小作文 / 起诉模板
├── lark-collect.md          # 飞书手动导出 + Open API 说明
├── evidence-checklist.md    # 证据收集清单
├── reference.md             # N、N+1、2N 与法条索引
├── scripts.md               # 沟通话术
├── user-profile.template.yaml
├── lark_export/             # 放置飞书导出（不提交具体内容）
└── scripts/
    ├── lark_evidence.py     # 证据关键词扫描
    ├── feishu_fetch.py      # 可选：飞书 API 拉消息
    └── requirements.txt
```

---

## 飞书 Open API（可选）

详见 [lark-collect.md](lark-collect.md)。需自行在 [飞书开放平台](https://open.feishu.cn/) 创建应用，并通过**环境变量**配置：

- `FEISHU_APP_ID`
- `FEISHU_APP_SECRET`
- `FEISHU_USER_ACCESS_TOKEN`
- `FEISHU_CHAT_IDS`

**切勿将 Token 写入代码或提交到仓库。**

---

## 术语速记

| 说法 | 含义 |
|------|------|
| **N** | 经济补偿（法定符合条件时） |
| **N+1** | 常见为 N + 代通知金（第 40 条且未提前 30 日书面通知） |
| **2N** | 违法解除时的赔偿金 |
| **N+2** | 无统一法定标准，多为协商溢价 |

---

## 贡献与许可

欢迎 Issue / PR：补充话术、地方法规备注、飞书导出格式适配等。

本项目采用 [MIT License](LICENSE)（如无 `LICENSE` 文件，以仓库后续添加为准）。

---

## 相关链接

- 本仓库：<https://github.com/z589533/LayoffCommunication>
- Claude Code 快速入门：<https://code.claude.com/docs/en/quickstart>
- Claude Code Skills 文档：<https://code.claude.com/docs/en/skills>
- 劳动合同法（参考）：中国人大网公开文本

---

**祝你协商顺利。必要时请专业律师协助。**
