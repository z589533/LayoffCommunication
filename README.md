# LayoffCommunication

面向**中国大陆**劳动者的离职 / 裁员协商 Cursor Skill：证据清单、N / N+1 / 2N 测算思路、谈判话术，以及**一键维权函、小作文、劳动仲裁申请书**；支持从**飞书 Lark** 导出内容中自动筛有利证据。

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

### Cursor 触发词示例

安装后对 Agent 说：

- `一键维权` / `一键小作文` / `一键起诉` / `一键全套`
- `采集飞书` / `采集lark`
- `裁员` `N+1` `劳动仲裁` `协商解除` 等

---

## 安装（Cursor）

### 方式一：克隆为个人 Skill（推荐）

```bash
git clone https://github.com/z589533/LayoffCommunication.git
```

将仓库目录复制或链接到 Cursor 个人 skills 路径，并确保文件夹名为 `china-labor-separation`（与 `SKILL.md` 内 `name` 一致）：

**Windows**

```text
%USERPROFILE%\.cursor\skills\china-labor-separation\
```

**macOS / Linux**

```text
~/.cursor/skills/china-labor-separation/
```

即：克隆后把 `LayoffCommunication` 文件夹**重命名**为 `china-labor-separation`，或克隆到上述路径下的 `china-labor-separation` 目录。

### 方式二：放在项目内

```text
你的项目/.cursor/skills/china-labor-separation/
```

复制本仓库全部文件到该目录即可。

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

4. **在 Cursor 中说**

   ```text
   采集飞书
   一键小作文
   ```

   Agent 会按 `SKILL.md` 流程填充 [one-click.md](one-click.md) 中的模板。

---

## 仓库结构

```text
LayoffCommunication/
├── SKILL.md                 # Cursor Skill 主入口（Agent 必读）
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

- 仓库：<https://github.com/z589533/LayoffCommunication>
- 劳动合同法（参考）：中国人大网公开文本

---

**祝你协商顺利。必要时请专业律师协助。**
