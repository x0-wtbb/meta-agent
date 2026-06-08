# Agents DB 100 整改后审计报告

审计对象：`agents_db_full_100.yaml`  
审计日期：2026-05-31  
结论：P0/P1 问题已整改，当前 YAML 可进入下一轮人工抽查；仍保留一个 P2 质量风险：部分 `user_complaints` 仍是评论页级别的紧密改写，不是逐条原文摘录。

## 1. 整改完成项

### Trigger 枚举

已将 4 条非法 `trigger: user_chat / workflow` 改为 `user_chat / event_driven`：

| id | name |
|---|---|
| 022 | Claygent / Clay |
| 055 | Copy.ai GTM AI |
| 056 | Anyword |
| 073 | Pry Financial |

二次校验：非法 trigger 数量为 0。

### MCP / plugin 数量

已将 57 条 `tools.mcp_or_plugin_count: -1` 改为 `0`，符合“整数，必填，无则 0”的强 schema。  
对被修改条目，已在 `tools.count_source` 中补充说明：本库不把用户动态配置或未披露的外部插件数计入该字段，按 0 记录。

二次校验：`mcp_or_plugin_count < 0` 数量为 0。

### Coze / 扣子中文反馈

#019 已替换原来的 B 站搜索页，并补充具体中文社区/教程来源：

- `https://www.zhihu.com/question/642114420`
- `https://ask.csdn.net/questions/9336283`
- `https://ask.csdn.net/questions/9293940`
- `https://ask.csdn.net/questions/8826348`
- `https://www.bilibili.com/video/BV1ux4y1J761/`

同时将 `user_complaints` 改成 3 条具体问题：工作流配置、Bot 无法触发工作流、代码节点 timeout。

### 闭源 leaked prompt 搜索留痕

新增 `sources_log.md`，对闭源产品记录 leaked prompt 检索结果：

- #001 Cursor：找到 leaked prompt/tools。
- #002 Claude Code：找到 leaked prompt/tools。
- #007 Manus：找到 leaked prompt/tools。
- #008 Intercom Fin：未找到可用 leaked prompt，已记录检索路径。
- #009 Decagon：未找到可用 leaked prompt，已记录检索路径。
- #010 Lindy：未找到可用 leaked prompt，已记录检索路径。
- #014 Jasper Agents：未找到可用 leaked prompt，已记录检索路径。
- #019 Coze / 扣子：未找到可用 leaked prompt，已记录检索路径。

### URL 404

已替换上一轮发现的失效 URL，涉及 ChatDev、BabyAGI、Replit Agent、OpenAI Operator、Zendesk AI Agents、Forethought、CoCounsel、Anyword、Hex、Vanna、Outerbase、Spellbook、Paradox、Numeric、Pry、EliseAI、Cresta、Kustomer、Langchain-Chatchat 等条目。

额外处理：

- #044 Phind 官方站点当前返回 404，已将主 URL 改为 Product Hunt 页面，并将 `evidence_level` 降为 `low_evidence`。

二次 URL 检查结果：

- 唯一 URL：423。
- `<400`：133。
- `401/403/429`：54，主要是反爬、登录墙或 Cloudflare，不按硬失败处理。
- timeout / DNS / reset：236，主要集中在 HN、Reddit、部分官网反爬；需要人工抽查时再逐个打开。
- 明确 `400/404/410`：0。

## 2. 二次硬 schema 校验

- 总条数：100。
- ID：`001-100` 连续。
- name：无重复。
- 顶层必填字段：缺失 0。
- `tools` / `control_flow` / `user_complaints` / `confidence` 子字段：缺失 0。
- `tools.built_in_count`：均为整数。
- `tools.mcp_or_plugin_count`：均为非负整数。
- `control_flow.primary`：均在允许枚举内。
- `trigger`：均由 `user_chat` / `scheduled` / `event_driven` / `api_call` / `hotkey` 组成。
- `user_complaints`：每条至少 2 条，且 `severity` / `type` 枚举合法。

## 3. 已同步文件

- `agents_db_sample26.yaml`
- `agents_db_sample26.md`
- `agents_db_batch1_027-050.yaml`
- `agents_db_batch1_027-050.md`
- `agents_db_batch2_051-075.yaml`
- `agents_db_batch2_051-075.md`
- `agents_db_batch3_076-100.yaml`
- `agents_db_batch3_076-100.md`
- `agents_db_full_100.yaml`
- `agents_db_full_100.md`
- `sources_log.md`

## 4. 残留 P2 风险

仍有 68 条 `user_complaints` 是评论页或讨论帖级别的紧密改写，常见前缀包括 `G2 用户反馈`、`Product Hunt 用户反馈`、`HN 讨论` 等。它们有具体来源 URL，但不是每条都锚定到单条评论、issue comment 或楼层。

这不影响 YAML 强校验，但会影响最终报告中“用户抱怨聚类”的证据强度。建议在写 `analysis_report.md` 前，再做一轮 complaint 原文升级：优先处理高权重商业产品和闭源产品，把评论页概括改成具体原文摘录或更精确的单条评论链接。
