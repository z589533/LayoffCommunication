# 飞书 / Lark 证据自动采集

## 目标

从 Lark **会话、群聊、云文档** 中提取对劳动争议有利的：时间线、对方原话、补偿承诺、裁员通知、加班指令、绩效/PIP、降薪调岗等。

## 三种采集路径（按推荐顺序）

| 路径 | 条件 | 命令 |
|------|------|------|
| **A. 目录扫描** | 用户已导出 txt/md/json/pdf 到本地 | `python scripts/lark_evidence.py --dir ./lark_export` |
| **B. 粘贴块** | 账号即将关闭，紧急复制 | 保存为 `lark_export/paste_YYYYMMDD.txt`，再跑 A |
| **C. Open API** | 已创建飞书应用且未封号 | `python scripts/feishu_fetch.py`（见下方配置） |

Agent 在用户说 **`采集飞书` `采集lark` `一键采集`** 时：
1. 检查 `profile.yaml` 的 `lark.export_dir` 是否存在文件  
2. 有文件 → **执行** `lark_evidence.py`，将 `lark_export/_evidence_report.md` 并入证据目录  
3. 无文件 → 引导用户完成「手动导出清单」，再重跑  

---

## 手动导出清单（账号关闭前 24 小时内完成）

### 会话 / 群聊

- [ ] 与 **HR / HRBP / 直属领导** 的单聊：移动端长按 → 多选 → 转发到**个人微信/邮箱**；或 PC 端逐段截图（含时间、头像、姓名）
- [ ] **部门群、公司裁员通知群**：导出含「优化、裁员、last day、补偿、N+1」的页面
- [ ] **日历会议**：裁员沟通会的邀请、纪要（若有 Lark 会议纪要，导出）
- [ ] 搜索关键词：`解除` `裁员` `优化` `协商` `补偿` `N+1` `辞退` `PIP` `不胜任` `违纪` `加班` `年假` `降薪` `调岗` `last day`

### 云文档（Lark Docs / 知识库）

- [ ] 绩效考核制度、PIP 文档、离职交接清单
- [ ] 组织架构调整、裁员方案（若可见）
- [ ] 打开文档 → **⋯** → 下载为 **PDF 或 Word**（权限不足则全文复制到 `lark_export/doc_标题.txt`）
- [ ] 记录文档链接、最后修改人、修改时间（截图）

### 邮件 / 审批

- [ ] 飞书邮箱中 HR 正式通知转发到个人邮箱
- [ ] 离职、补偿相关 **审批流** 截图（含审批节点时间）

### 保存规范

```
lark_export/
├── chat_hr_王某.txt
├── chat_manager.txt
├── group_研发部优化.json      # 可选，脚本可解析简单 JSON
├── doc_绩效考核制度.pdf
└── paste_20260526.txt
```

文件名建议含：**对象_主题_日期**。

---

## Open API 配置（路径 C，可选）

1. 登录 [飞书开放平台](https://open.feishu.cn/) 创建企业自建应用  
2. 权限（按需申请）：`im:message`、`im:message:readonly`、`docx:document:readonly`、`contact:user.base:readonly`  
3. 用户授权获取 `user_access_token`（勿写入代码仓库）  
4. 在本机环境变量或 `.env`（加入 `.gitignore`）中设置：

```bash
FEISHU_APP_ID=cli_xxxx
FEISHU_APP_SECRET=xxxx
FEISHU_USER_ACCESS_TOKEN=u-xxxx    # 用户授权 token，有过期时间
FEISHU_CHAT_IDS=oc_xxx,oc_yyy       # 要拉取的会话 chat_id，逗号分隔
LARK_EXPORT_DIR=./lark_export
```

5. 安装依赖并执行：

```bash
cd china-labor-separation/scripts
pip install -r requirements.txt
python feishu_fetch.py
python lark_evidence.py --dir ../lark_export
```

**安全**：Token 仅放环境变量；Agent 不得要求用户把 Token 贴进公开对话；公司安全规范禁止时改用手动路径 A/B。

---

## 有利证据识别规则（脚本与 Agent 共用）

| 类型 | 关键词示例 | 证明目的 |
|------|------------|----------|
| 解除意思 | 解除、辞退、last day、不再续签、优化离场 | 解除事实与时间点 |
| 补偿谈判 | N+1、补偿、赔偿金、协商解除、方案 | 公司自认或报价 |
| 程序瑕疵 | 今天签、不签没有、口头通知 | 胁迫、未提前30日 |
| 加班 | 加班、周末、紧急上线、调休 | 加班费请求 |
| 绩效争议 | PIP、不胜任、C/D、低绩效 | 抗辩违法解除 |
| 调岗降薪 | 调岗、降薪、变更合同 | 第35/40条争议 |
| 社保福利 | 社保、公积金、按最低 | 监察筹码 |

输出：`lark_export/_evidence_report.md`（时间线 + 高价值摘录 + 建议证据编号）。

---

## Agent 采集后必做

1. 将报告条目合并进 [one-click.md](one-click.md) §5 证据目录  
2. 询问用户：「是否补充确认」后，再运行 `一键小作文` / `一键起诉`  
3. 提醒：飞书内容可能含 **商业秘密**，仲裁提交时做必要脱敏；仅提交与争议相关页  
