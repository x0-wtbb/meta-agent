# Patterns v1_draft Status

## 当前状态

- 13 张模式卡片均已完成 when_to_recommend / when_NOT_to_recommend 字段
- 标记为 `v1_draft` 质量等级
- 已知存在 4 类质量问题(见下文)
- 当前已合并到 recommendation_rules.yaml 供 meta-agent 运行时消费

## 已知问题

### 问题 1: signal 来源不纯
部分 user_signals 是从模式卡片的 defining_constraints / unique_design_choice 反推的,
不是严格从 db 案例的 user_complaints 字段抽取的。
影响: 部分 signal 偏术语化 / 偏开发者视角,真实用户可能不会这么表达。

### 问题 2: signal 颗粒度粗
多个判断点被压缩在一条 signal 里,例如:
"用户说 '在 VS Code/JetBrains/终端里改代码'、'不要离开 IDE/CLI'、'和 git 流程配合'"
这本应拆成 3 条独立 signal。
影响: meta-agent 运行时无法精确匹配单个判断点。

### 问题 3: 缺 evidence 追溯
每条 signal 应有 evidence_cases (case_id + quote 引用),
但当前只是字符串,无法追溯到具体 db 来源。
影响: 无法验证 signal 是否真有 user_complaints 支撑。

### 问题 4: when_NOT_to_recommend 结构扁平
每条 redirect 是单行字符串,缺 redirect_reason 和 evidence_cases 子字段。
影响: meta-agent 解释"为什么不推荐"时缺依据。

## 不返工的原因

1. v1 质量(60-70 分)已够 meta-agent 主代码跑通
2. 真正质量瓶颈是"缺乏真实用户语言数据",Codex 重写一遍无法解决根因
3. 等 meta-agent v1 上线后,真实用户的匹配失败案例 → 精准定位哪条 signal 该改
4. 基于真实反馈的迭代比预先重写高效 10 倍

## 迭代触发条件

当满足以下任一条件,启动 v2 迭代:

- meta-agent 收集到 10-20 条真实用户输入后,跑测试发现匹配错误率 > 30%
- 某个具体 pattern 反复匹配失败 → 单独 patch 该 pattern 的 signals
- 用户反馈"推荐理由不清晰" → 补 when_NOT_to_recommend 的 redirect_reason

## v2 升级 schema (未来工作,仅记录,现在不做)

```yaml
when_to_recommend:
  user_signals:
    - signal: "用户提到 IDE 或编辑器"  # 拆成原子条件
      evidence_cases:
        - case_id: "001"
          quote: "原文摘录"
      confidence: "high"  # high / medium / low
  task_signals: [类似结构]

when_NOT_to_recommend:
  - condition: "用户希望长任务无人值守"
    redirect_to: "P-02"
    redirect_reason: "P-01 设计是用户审每一步,长任务无人值守是 P-02 Devin 型定位"
    evidence_cases: ["001", "002"]
```

## 文件清单

修改的文件:
- patterns/P-01 到 P-13 (13 个 yaml,每个追加 quality_metadata)
- recommendation_rules.yaml (顶部加 metadata block)

新建文件:
- patterns/V1_DRAFT_STATUS.md (本文档)
