# Sources Log

生成时间：2026-05-31

说明：本文件按案例记录 YAML 中使用的来源，并补充闭源产品 leaked prompt 检索留痕。它不是新增事实来源的替代品，而是方便回溯和抽查的索引。

## 001 Cursor

- evidence_level: leaked
- url: https://cursor.com/docs
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Cursor%20Prompts/Agent%20Prompt%202025-09-03.txt
- closed_source_prompt_search:
  - 结果：找到 leaked prompt/tools。
  - 检查：x1xhlol/system-prompts-and-models-of-ai-tools、elder-plinius/L1B3RT4S。
- sources:
  - https://cursor.com/docs
  - https://cursor.com/docs/rules
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Cursor%20Prompts/Agent%20Tools%20v1.0.json
  - https://github.com/elder-plinius/L1B3RT4S/blob/main/CURSOR.mkd
  - https://www.producthunt.com/products/cursor
  - https://forum.cursor.com/t/cursor-usage-spikes-are-becoming-impossible-to-explain/161244
  - https://forum.cursor.com/t/cursor-deleted-wiped-my-whole-hard-drive/161468
- complaint_sources:
  - https://forum.cursor.com/t/cursor-usage-spikes-are-becoming-impossible-to-explain/161244
  - https://forum.cursor.com/t/cursor-deleted-wiped-my-whole-hard-drive/161468

## 002 Claude Code

- evidence_level: leaked
- url: https://code.claude.com/docs/en/overview
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Anthropic/Claude%20Code/Prompt.txt
- closed_source_prompt_search:
  - 结果：找到 leaked prompt/tools。
  - 检查：x1xhlol/system-prompts-and-models-of-ai-tools。
- sources:
  - https://code.claude.com/docs/en/overview
  - https://docs.anthropic.com/en/docs/claude-code/memory
  - https://www.anthropic.com/engineering/claude-code-best-practices
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Anthropic/Claude%20Code/Tools.json
  - https://github.com/anthropics/claude-code/issues/60529
  - https://github.com/anthropics/claude-code/issues/57019
- complaint_sources:
  - https://github.com/anthropics/claude-code/issues/60529
  - https://github.com/anthropics/claude-code/issues/57019

## 003 Aider

- evidence_level: primary_sources_ok
- url: https://github.com/Aider-AI/aider
- system_prompt_url: https://github.com/Aider-AI/aider/blob/main/aider/coders/base_prompts.py
- sources:
  - https://github.com/Aider-AI/aider
  - https://aider.chat/docs/
  - https://github.com/Aider-AI/aider/blob/main/aider/coders/base_prompts.py
  - https://github.com/Aider-AI/aider/issues/3651
  - https://github.com/Aider-AI/aider/issues/5071
- complaint_sources:
  - https://github.com/Aider-AI/aider/issues/3651
  - https://github.com/Aider-AI/aider/issues/5071

## 004 Cline

- evidence_level: primary_sources_ok
- url: https://github.com/cline/cline
- system_prompt_url: https://github.com/cline/cline/tree/main/apps/vscode/src/core/prompts/system-prompt
- sources:
  - https://github.com/cline/cline
  - https://docs.cline.bot/core-workflows/plan-and-act
  - https://docs.cline.bot/tools-reference/all-cline-tools
  - https://github.com/cline/cline/tree/main/apps/vscode/src/core/prompts/system-prompt
  - https://github.com/cline/cline/issues/4384
  - https://github.com/cline/cline/issues/4540
- complaint_sources:
  - https://github.com/cline/cline/issues/4384
  - https://github.com/cline/cline/issues/4540

## 005 Browser Use

- evidence_level: primary_sources_ok
- url: https://github.com/browser-use/browser-use
- system_prompt_url: https://github.com/browser-use/browser-use/blob/main/browser_use/agent/system_prompts/system_prompt.md
- sources:
  - https://github.com/browser-use/browser-use
  - https://docs.browser-use.com/cloud/agent/quickstart
  - https://docs.browser-use.com/cloud/agent/human-in-the-loop
  - https://github.com/browser-use/browser-use/blob/main/browser_use/agent/system_prompts/system_prompt.md
  - https://news.ycombinator.com/item?id=43173378
  - https://github.com/browser-use/browser-use/issues/4579
- complaint_sources:
  - https://github.com/browser-use/browser-use/issues/4579
  - https://github.com/browser-use/browser-use/issues/4471

## 006 Skyvern

- evidence_level: primary_sources_ok
- url: https://github.com/Skyvern-AI/skyvern
- system_prompt_url: https://github.com/Skyvern-AI/skyvern/blob/main/skyvern/forge/prompts.py
- sources:
  - https://github.com/Skyvern-AI/skyvern
  - https://docs.skyvern.com/
  - https://news.ycombinator.com/item?id=41936745
  - https://github.com/Skyvern-AI/skyvern/issues/5756
  - https://github.com/Skyvern-AI/skyvern/issues/3806
- complaint_sources:
  - https://github.com/Skyvern-AI/skyvern/issues/5756
  - https://github.com/Skyvern-AI/skyvern/issues/3806

## 007 Manus

- evidence_level: leaked
- url: https://manus.im
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Manus%20Agent%20Tools%20%26%20Prompt/Prompt.txt
- closed_source_prompt_search:
  - 结果：找到 leaked prompt/tools。
  - 检查：x1xhlol/system-prompts-and-models-of-ai-tools。
- sources:
  - https://manus.im
  - https://docs.manus.im/
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Manus%20Agent%20Tools%20%26%20Prompt/tools.json
  - https://36kr.com/p/3210132731478918
  - https://www.thepaper.cn/newsDetail_forward_30377032
  - https://hub.baai.ac.cn/view/45643
  - https://hub.baai.ac.cn/view/45725
- complaint_sources:
  - https://36kr.com/p/3210132731478918
  - https://www.thepaper.cn/newsDetail_forward_30377032

## 008 Intercom Fin

- evidence_level: primary_sources_ok
- url: https://fin.ai
- system_prompt_url: unknown
- closed_source_prompt_search:
  - 结果：未找到可用 leaked prompt。
  - 检索：Intercom Fin system prompt leaked；GitHub x1xhlol root；GitHub elder-plinius root；LMSYS/arena 相关搜索。
- sources:
  - https://fin.ai
  - https://www.intercom.com/help/en/collections/6485365-fin-ai-agent
  - https://www.intercom.com/help/en/articles/9440354-knowledge-sources-to-power-ai-agents-and-self-serve-support
  - https://www.intercom.com/help/en/articles/9569407-fin-ai-agent-actions-beta
  - https://www.reddit.com/r/SaaS/comments/1isn427/pros_and_cons_of_intercom_ai_agent/
- complaint_sources:
  - https://www.reddit.com/r/SaaS/comments/1isn427/pros_and_cons_of_intercom_ai_agent/
  - https://www.reddit.com/r/SaaS/comments/1isn427/pros_and_cons_of_intercom_ai_agent/

## 009 Decagon

- evidence_level: low_evidence
- url: https://decagon.ai
- system_prompt_url: unknown
- closed_source_prompt_search:
  - 结果：未找到可用 leaked prompt。
  - 检索：Decagon AI system prompt leaked；GitHub x1xhlol root；GitHub elder-plinius root；LMSYS/arena 相关搜索。
- sources:
  - https://decagon.ai
  - https://a16z.com/announcement/investing-in-decagon/
  - https://www.forbes.com/companies/decagon/
  - https://www.theinformation.com/articles/customer-support-ai-startup-decagon-talks-raise-4-billion-valuation/
  - https://www.reddit.com/r/Substack/comments/1hhzyoz
  - https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/
- complaint_sources:
  - https://www.reddit.com/r/Substack/comments/1hhzyoz
  - https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/

## 010 Lindy

- evidence_level: primary_sources_ok
- url: https://www.lindy.ai
- system_prompt_url: unknown
- closed_source_prompt_search:
  - 结果：未找到可用 leaked prompt。
  - 检索：Lindy AI system prompt leaked；GitHub x1xhlol root；GitHub elder-plinius root；LMSYS/arena 相关搜索。
- sources:
  - https://www.lindy.ai
  - https://docs.lindy.ai
  - https://www.producthunt.com/products/lindy
- complaint_sources:
  - https://www.producthunt.com/products/lindy
  - https://www.producthunt.com/products/lindy

## 011 Perplexity

- evidence_level: primary_sources_ok
- url: https://www.perplexity.ai
- system_prompt_url: unknown
- sources:
  - https://www.perplexity.ai
  - https://www.perplexity.ai/hub/faq
  - https://www.producthunt.com/products/perplexity-ai
  - https://news.ycombinator.com/item?id=39759181
- complaint_sources:
  - https://www.producthunt.com/products/perplexity-ai
  - https://news.ycombinator.com/item?id=39759181

## 012 GPT Researcher

- evidence_level: primary_sources_ok
- url: https://github.com/assafelovic/gpt-researcher
- system_prompt_url: https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/prompts.py
- sources:
  - https://github.com/assafelovic/gpt-researcher
  - https://docs.gptr.dev/
  - https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/prompts.py
  - https://github.com/assafelovic/gpt-researcher/issues/1572
  - https://github.com/assafelovic/gpt-researcher/issues/1732
- complaint_sources:
  - https://github.com/assafelovic/gpt-researcher/issues/1572
  - https://github.com/assafelovic/gpt-researcher/issues/1732

## 013 STORM

- evidence_level: primary_sources_ok
- url: https://github.com/stanford-oval/storm
- system_prompt_url: https://github.com/stanford-oval/storm/blob/main/knowledge_storm/collaborative_storm/modules/co_storm_agents.py
- sources:
  - https://github.com/stanford-oval/storm
  - https://arxiv.org/abs/2402.14207
  - https://github.com/stanford-oval/storm/blob/main/knowledge_storm/collaborative_storm/modules/co_storm_agents.py
  - https://github.com/stanford-oval/storm/issues/333
  - https://github.com/stanford-oval/storm/issues/231
- complaint_sources:
  - https://github.com/stanford-oval/storm/issues/333
  - https://github.com/stanford-oval/storm/issues/231

## 014 Jasper Agents

- evidence_level: primary_sources_ok
- url: https://www.jasper.ai/agents
- system_prompt_url: unknown
- closed_source_prompt_search:
  - 结果：未找到可用 leaked prompt。
  - 检索：Jasper Agents system prompt leaked；GitHub x1xhlol root；GitHub elder-plinius root；LMSYS/arena 相关搜索。
- sources:
  - https://www.jasper.ai/agents
  - https://help.jasper.ai
  - https://developers.jasper.ai/
  - https://www.producthunt.com/products/jasper
- complaint_sources:
  - https://www.producthunt.com/products/jasper
  - https://www.producthunt.com/products/jasper

## 015 PandasAI

- evidence_level: primary_sources_ok
- url: https://github.com/sinaptik-ai/pandas-ai
- system_prompt_url: https://github.com/sinaptik-ai/pandas-ai/blob/main/pandasai/core/prompts/generate_system_message.py
- sources:
  - https://github.com/sinaptik-ai/pandas-ai
  - https://docs.pandas-ai.com/v3/agent
  - https://github.com/sinaptik-ai/pandas-ai/blob/main/pandasai/core/prompts/generate_system_message.py
  - https://github.com/sinaptik-ai/pandas-ai/issues/1887
  - https://github.com/sinaptik-ai/pandas-ai/issues/1856
- complaint_sources:
  - https://github.com/sinaptik-ai/pandas-ai/issues/1887
  - https://github.com/sinaptik-ai/pandas-ai/issues/1856

## 016 CrewAI

- evidence_level: primary_sources_ok
- url: https://github.com/crewAIInc/crewAI
- system_prompt_url: https://github.com/crewAIInc/crewAI/blob/main/lib/crewai/src/crewai/utilities/prompts.py
- sources:
  - https://github.com/crewAIInc/crewAI
  - https://docs.crewai.com/concepts/agents
  - https://docs.crewai.com/concepts/crews
  - https://github.com/crewAIInc/crewAI/blob/main/lib/crewai/src/crewai/utilities/prompts.py
  - https://github.com/crewAIInc/crewAI/blob/main/lib/crewai/src/crewai/translations/en.json
  - https://github.com/crewAIInc/crewAI/issues/5802
- complaint_sources:
  - https://github.com/crewAIInc/crewAI/issues/5802
  - https://github.com/crewAIInc/crewAI/issues/5817

## 017 AutoGen

- evidence_level: primary_sources_ok
- url: https://github.com/microsoft/autogen
- system_prompt_url: https://github.com/microsoft/autogen/blob/main/python/packages/autogen-agentchat/src/autogen_agentchat/agents/_assistant_agent.py
- sources:
  - https://github.com/microsoft/autogen
  - https://microsoft.github.io/autogen/
  - https://github.com/microsoft/autogen/blob/main/python/packages/autogen-agentchat/src/autogen_agentchat/agents/_assistant_agent.py
  - https://github.com/microsoft/autogen/issues/7409
  - https://github.com/microsoft/autogen/issues/3575
- complaint_sources:
  - https://github.com/microsoft/autogen/issues/7409
  - https://github.com/microsoft/autogen/issues/3575

## 018 Dify

- evidence_level: primary_sources_ok
- url: https://github.com/langgenius/dify
- system_prompt_url: https://github.com/langgenius/dify/blob/main/api/core/agent/prompt/template.py
- sources:
  - https://github.com/langgenius/dify
  - https://docs.dify.ai/en/use-dify/getting-started/introduction
  - https://docs.dify.ai/en/develop-plugin/dev-guides-and-walkthroughs/agent-strategy-plugin
  - https://github.com/langgenius/dify/blob/main/api/core/agent/prompt/template.py
  - https://github.com/langgenius/dify/issues/36215
- complaint_sources:
  - https://github.com/langgenius/dify/issues/36215
  - https://github.com/langgenius/dify/issues/36283

## 019 Coze / 扣子

- evidence_level: primary_sources_ok
- url: https://www.coze.cn
- system_prompt_url: unknown
- closed_source_prompt_search:
  - 结果：未找到可用 leaked prompt。
  - 检索：Coze system prompt leaked；site:github.com/x1xhlol/system-prompts-and-models-of-ai-tools Coze；site:github.com/elder-plinius/L1B3RT4S Coze；LMSYS/arena 相关搜索。
- sources:
  - https://www.coze.cn
  - https://www.coze.cn/open/docs
  - https://www.coze.com/open/docs
  - https://www.zhihu.com/question/642114420
  - https://zhuanlan.zhihu.com/p/691215866
  - https://www.bilibili.com/video/BV1ux4y1J761/
  - https://ask.csdn.net/questions/9336283
  - https://ask.csdn.net/questions/9293940
  - https://ask.csdn.net/questions/8826348
- complaint_sources:
  - https://www.zhihu.com/question/642114420
  - https://ask.csdn.net/questions/9336283
  - https://ask.csdn.net/questions/9293940

## 020 AgentGPT

- evidence_level: archived
- url: https://github.com/reworkd/AgentGPT
- system_prompt_url: https://github.com/reworkd/AgentGPT/blob/main/platform/reworkd_platform/web/api/agent/prompts.py
- sources:
  - https://github.com/reworkd/AgentGPT
  - https://github.com/reworkd/AgentGPT/blob/main/next/posts/Understanding-AgentGPT.mdx
  - https://github.com/reworkd/AgentGPT/blob/main/platform/reworkd_platform/web/api/agent/prompts.py
  - https://www.producthunt.com/products/agentgpt
  - https://news.ycombinator.com/item?id=36079382
  - https://github.com/reworkd/AgentGPT/issues/312
- complaint_sources:
  - https://github.com/reworkd/AgentGPT/issues/312
  - https://github.com/reworkd/AgentGPT/issues/629

## 021 Harvey

- evidence_level: primary_sources_ok
- url: https://www.harvey.ai
- system_prompt_url: unknown
- sources:
  - https://www.harvey.ai
  - https://www.harvey.ai/platform
  - https://www.harvey.ai/blog
  - https://news.ycombinator.com/item?id=46155092
  - https://news.ycombinator.com/item?id=47524570
- complaint_sources:
  - https://news.ycombinator.com/item?id=46155092
  - https://news.ycombinator.com/item?id=47524570

## 022 Claygent / Clay

- evidence_level: primary_sources_ok
- url: https://www.clay.com
- system_prompt_url: unknown
- sources:
  - https://www.clay.com
  - https://docs.clay.com
  - https://www.g2.com/products/clay-clay/reviews
  - https://www.producthunt.com/products/clay-earth
- complaint_sources:
  - https://www.g2.com/products/clay-clay/reviews
  - https://www.producthunt.com/products/clay-earth

## 023 智谱 AutoGLM

- evidence_level: primary_sources_ok
- url: https://github.com/zai-org/Open-AutoGLM
- system_prompt_url: unknown
- sources:
  - https://github.com/zai-org/Open-AutoGLM
  - https://github.com/zai-org/Open-AutoGLM/issues/224
  - https://github.com/zai-org/Open-AutoGLM/issues/364
  - https://www.zhipuai.cn/
- complaint_sources:
  - https://github.com/zai-org/Open-AutoGLM/issues/224
  - https://github.com/zai-org/Open-AutoGLM/issues/364

## 024 ChatDev

- evidence_level: primary_sources_ok
- url: https://github.com/OpenBMB/ChatDev
- system_prompt_url: https://github.com/OpenBMB/ChatDev/blob/main/yaml_instance/ChatDev_v1.yaml
- sources:
  - https://github.com/OpenBMB/ChatDev
  - https://arxiv.org/abs/2307.07924
  - https://github.com/OpenBMB/ChatDev/blob/main/yaml_instance/ChatDev_v1.yaml
  - https://news.ycombinator.com/item?id=37634256
  - https://github.com/OpenBMB/ChatDev/issues/493
- complaint_sources:
  - https://github.com/OpenBMB/ChatDev/issues/493
  - https://news.ycombinator.com/item?id=37634256

## 025 BabyAGI

- evidence_level: legacy
- url: https://github.com/yoheinakajima/babyagi
- system_prompt_url: https://github.com/yoheinakajima/babyagi/blob/main/babyagi/functionz/packs/drafts/react_agent.py
- sources:
  - https://github.com/yoheinakajima/babyagi
  - https://github.com/yoheinakajima/babyagi/blob/main/babyagi/functionz/packs/drafts/react_agent.py
  - https://news.ycombinator.com/item?id=35581443
  - https://news.ycombinator.com/item?id=35532509
  - https://github.com/yoheinakajima/babyagi/issues/400
- complaint_sources:
  - https://news.ycombinator.com/item?id=35581443
  - https://github.com/yoheinakajima/babyagi/issues/400

## 026 Adept ACT-1

- evidence_level: legacy
- url: https://www.adept.ai/blog/act-1
- system_prompt_url: unknown
- sources:
  - https://www.adept.ai/blog/act-1
  - https://news.ycombinator.com/item?id=32916732
  - https://news.ycombinator.com/item?id=32842860
  - https://techcrunch.com/2024/06/28/amazon-hires-founders-away-from-ai-startup-adept/
- complaint_sources:
  - https://news.ycombinator.com/item?id=32916732
  - https://techcrunch.com/2024/06/28/amazon-hires-founders-away-from-ai-startup-adept/

## 027 Devin

- evidence_level: leaked
- url: https://devin.ai
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Devin%20AI/Prompt.txt
- sources:
  - https://devin.ai
  - https://docs.devin.ai
  - https://www.cognition.ai/blog/introducing-devin
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Devin%20AI/Prompt.txt
  - https://news.ycombinator.com/item?id=42404132
  - https://news.ycombinator.com/item?id=40309490
- complaint_sources:
  - https://news.ycombinator.com/item?id=42404132
  - https://news.ycombinator.com/item?id=40309490

## 028 Replit Agent

- evidence_level: leaked
- url: https://replit.com/ai
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Replit/Prompt.txt
- sources:
  - https://replit.com/ai
  - https://docs.replit.com/replitai/agent
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Replit/Tools.json
  - https://news.ycombinator.com/item?id=44632270
  - https://news.ycombinator.com/item?id=41458940
- complaint_sources:
  - https://news.ycombinator.com/item?id=44632270
  - https://news.ycombinator.com/item?id=41458940

## 029 Bolt.new

- evidence_level: primary_sources_ok
- url: https://bolt.new
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Open%20Source%20prompts/Bolt/Prompt.txt
- sources:
  - https://bolt.new
  - https://github.com/stackblitz/bolt.new
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Open%20Source%20prompts/Bolt/Prompt.txt
  - https://news.ycombinator.com/item?id=41840323
  - https://news.ycombinator.com/item?id=46321594
  - https://news.ycombinator.com/item?id=41797642
- complaint_sources:
  - https://news.ycombinator.com/item?id=46321594
  - https://news.ycombinator.com/item?id=41797642

## 030 OpenHands

- evidence_level: primary_sources_ok
- url: https://github.com/OpenHands/OpenHands
- system_prompt_url: https://github.com/OpenHands/OpenHands/blob/main/skills/default-tools.md
- sources:
  - https://github.com/OpenHands/OpenHands
  - https://docs.all-hands.dev
  - https://github.com/OpenHands/OpenHands/blob/main/skills/default-tools.md
  - https://github.com/OpenHands/OpenHands/issues/12653
  - https://github.com/OpenHands/OpenHands/issues/13603
- complaint_sources:
  - https://github.com/OpenHands/OpenHands/issues/12653
  - https://github.com/OpenHands/OpenHands/issues/13603

## 031 OpenAI Operator

- evidence_level: primary_sources_ok
- url: https://openai.com/index/introducing-operator/
- system_prompt_url: unknown
- sources:
  - https://openai.com/index/introducing-operator/
  - https://news.ycombinator.com/item?id=42816506
  - https://news.ycombinator.com/item?id=42808043
- complaint_sources:
  - https://news.ycombinator.com/item?id=42816506
  - https://news.ycombinator.com/item?id=42808043

## 032 Anthropic Computer Use API

- evidence_level: primary_sources_ok
- url: https://docs.anthropic.com/en/docs/agents-and-tools/computer-use
- system_prompt_url: unknown
- sources:
  - https://docs.anthropic.com/en/docs/agents-and-tools/computer-use
  - https://www.anthropic.com/news/3-5-models-and-computer-use
  - https://news.ycombinator.com/item?id=41958550
  - https://news.ycombinator.com/item?id=41938051
- complaint_sources:
  - https://news.ycombinator.com/item?id=41958550
  - https://news.ycombinator.com/item?id=41938051

## 033 Stagehand

- evidence_level: primary_sources_ok
- url: https://github.com/browserbase/stagehand
- system_prompt_url: unknown
- sources:
  - https://github.com/browserbase/stagehand
  - https://docs.stagehand.dev
  - https://github.com/browserbase/stagehand/issues/868
  - https://github.com/browserbase/stagehand/issues/972
- complaint_sources:
  - https://github.com/browserbase/stagehand/issues/868
  - https://github.com/browserbase/stagehand/issues/972

## 034 Anchor Browser

- evidence_level: primary_sources_ok
- url: https://anchorbrowser.io
- system_prompt_url: unknown
- sources:
  - https://anchorbrowser.io
  - https://docs.anchorbrowser.io
  - https://app.composio.dev/app/anchorbrowser
  - https://www.reddit.com/r/BrowserUse/comments/1ku0btc/browser_agents_are_actually_crossing_the_chasm/
  - https://news.ycombinator.com/item?id=46600252
- complaint_sources:
  - https://www.reddit.com/r/BrowserUse/comments/1ku0btc/browser_agents_are_actually_crossing_the_chasm/
  - https://news.ycombinator.com/item?id=46600252

## 035 Sierra

- evidence_level: primary_sources_ok
- url: https://sierra.ai
- system_prompt_url: unknown
- sources:
  - https://sierra.ai
  - https://sierra.ai/platform
  - https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/
- complaint_sources:
  - https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/
  - https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/

## 036 Ada AI Agent

- evidence_level: primary_sources_ok
- url: https://www.ada.cx
- system_prompt_url: unknown
- sources:
  - https://www.ada.cx
  - https://docs.ada.cx
  - https://www.g2.com/products/ada/reviews
- complaint_sources:
  - https://www.g2.com/products/ada/reviews
  - https://www.g2.com/products/ada/reviews

## 037 Zendesk AI Agents

- evidence_level: primary_sources_ok
- url: https://www.zendesk.com/service/ai-agents/
- system_prompt_url: unknown
- sources:
  - https://www.zendesk.com/service/ai-agents/
  - https://www.g2.com/products/zendesk-support-suite/reviews
- complaint_sources:
  - https://www.g2.com/products/zendesk-support-suite/reviews
  - https://www.g2.com/products/zendesk-support-suite/reviews

## 038 Forethought AI Agent

- evidence_level: primary_sources_ok
- url: https://forethought.ai
- system_prompt_url: unknown
- sources:
  - https://forethought.ai
  - https://forethought.ai/platform/solve
  - https://www.g2.com/products/forethought-ai/reviews
- complaint_sources:
  - https://www.g2.com/products/forethought-ai/reviews
  - https://www.g2.com/products/forethought-ai/reviews

## 039 Rabbit R1

- evidence_level: legacy
- url: https://www.rabbit.tech/rabbit-r1
- system_prompt_url: unknown
- sources:
  - https://www.rabbit.tech/rabbit-r1
  - https://news.ycombinator.com/item?id=40435328
  - https://news.ycombinator.com/item?id=40226766
- complaint_sources:
  - https://news.ycombinator.com/item?id=40435328
  - https://news.ycombinator.com/item?id=40226766

## 040 Notion AI

- evidence_level: leaked
- url: https://www.notion.com/product/ai
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/NotionAi/Prompt.txt
- sources:
  - https://www.notion.com/product/ai
  - https://www.notion.com/help/category/notion-ai
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/NotionAi/tools.json
  - https://news.ycombinator.com/item?id=37605045
  - https://news.ycombinator.com/item?id=46531565
- complaint_sources:
  - https://news.ycombinator.com/item?id=37605045
  - https://news.ycombinator.com/item?id=46531565

## 041 Limitless

- evidence_level: primary_sources_ok
- url: https://www.limitless.ai
- system_prompt_url: unknown
- sources:
  - https://www.limitless.ai
  - https://news.ycombinator.com/item?id=40087326
  - https://news.ycombinator.com/item?id=46166356
- complaint_sources:
  - https://news.ycombinator.com/item?id=40087326
  - https://news.ycombinator.com/item?id=46166356

## 042 Inflection Pi

- evidence_level: legacy
- url: https://pi.ai
- system_prompt_url: unknown
- sources:
  - https://pi.ai
  - https://inflection.ai/inflection-1
  - https://news.ycombinator.com/item?id=39648153
  - https://techcrunch.com/2024/03/19/microsoft-hires-inflection-founders-to-run-new-consumer-ai-division/
- complaint_sources:
  - https://news.ycombinator.com/item?id=39648153
  - https://techcrunch.com/2024/03/19/microsoft-hires-inflection-founders-to-run-new-consumer-ai-division/

## 043 Genspark

- evidence_level: primary_sources_ok
- url: https://www.genspark.ai
- system_prompt_url: unknown
- sources:
  - https://www.genspark.ai
  - https://news.ycombinator.com/item?id=45423093
  - https://news.ycombinator.com/item?id=45545933
- complaint_sources:
  - https://news.ycombinator.com/item?id=45423093
  - https://news.ycombinator.com/item?id=45545933

## 044 Phind

- evidence_level: low_evidence
- url: https://www.producthunt.com/products/phind
- system_prompt_url: unknown
- sources:
  - https://www.producthunt.com/products/phind
  - https://news.ycombinator.com/item?id=43039308
  - https://news.ycombinator.com/item?id=39928124
  - https://news.ycombinator.com/item?id=36469369
- complaint_sources:
  - https://news.ycombinator.com/item?id=43039308
  - https://news.ycombinator.com/item?id=39928124

## 045 SciSpace Copilot

- evidence_level: primary_sources_ok
- url: https://typeset.io
- system_prompt_url: unknown
- sources:
  - https://typeset.io
  - https://typeset.io/copilot
  - https://www.g2.com/products/scispace/reviews
  - https://www.producthunt.com/products/scispace
- complaint_sources:
  - https://www.g2.com/products/scispace/reviews
  - https://www.producthunt.com/products/scispace

## 046 Lex

- evidence_level: primary_sources_ok
- url: https://lex.page
- system_prompt_url: unknown
- sources:
  - https://lex.page
  - https://www.producthunt.com/products/lex
  - https://news.ycombinator.com/item?id=37239923
- complaint_sources:
  - https://news.ycombinator.com/item?id=37239923
  - https://www.producthunt.com/products/lex

## 047 Sudowrite

- evidence_level: primary_sources_ok
- url: https://www.sudowrite.com
- system_prompt_url: unknown
- sources:
  - https://www.sudowrite.com
  - https://www.producthunt.com/products/sudowrite
  - https://news.ycombinator.com/item?id=24134441
- complaint_sources:
  - https://news.ycombinator.com/item?id=24134441
  - https://www.producthunt.com/products/sudowrite

## 048 Julius

- evidence_level: primary_sources_ok
- url: https://julius.ai
- system_prompt_url: unknown
- sources:
  - https://julius.ai
  - https://help.julius.ai
  - https://news.ycombinator.com/item?id=39849634
  - https://www.producthunt.com/products/julius-ai
- complaint_sources:
  - https://news.ycombinator.com/item?id=39849634
  - https://www.producthunt.com/products/julius-ai

## 049 LangGraph

- evidence_level: primary_sources_ok
- url: https://github.com/langchain-ai/langgraph
- system_prompt_url: unknown
- sources:
  - https://github.com/langchain-ai/langgraph
  - https://langchain-ai.github.io/langgraph/
  - https://github.com/langchain-ai/langgraph/issues/7780
  - https://github.com/langchain-ai/langgraph/issues/6792
- complaint_sources:
  - https://github.com/langchain-ai/langgraph/issues/7780
  - https://github.com/langchain-ai/langgraph/issues/6792

## 050 CoCounsel

- evidence_level: primary_sources_ok
- url: https://legal.thomsonreuters.com/en/products/cocounsel-core
- system_prompt_url: unknown
- sources:
  - https://legal.thomsonreuters.com/en/products/cocounsel-core
  - https://news.ycombinator.com/item?id=40576238
  - https://news.ycombinator.com/item?id=45824664
- complaint_sources:
  - https://news.ycombinator.com/item?id=40576238
  - https://news.ycombinator.com/item?id=45824664

## 051 Elicit

- evidence_level: primary_sources_ok
- url: https://elicit.com
- system_prompt_url: unknown
- sources:
  - https://elicit.com
  - https://support.elicit.com
  - https://www.g2.com/products/elicit/reviews
  - https://www.producthunt.com/products/elicit
- complaint_sources:
  - https://www.g2.com/products/elicit/reviews
  - https://www.producthunt.com/products/elicit

## 052 Consensus

- evidence_level: primary_sources_ok
- url: https://consensus.app
- system_prompt_url: unknown
- sources:
  - https://consensus.app
  - https://help.consensus.app
  - https://www.producthunt.com/products/consensus
  - https://www.g2.com/products/consensus/reviews
- complaint_sources:
  - https://www.producthunt.com/products/consensus
  - https://www.g2.com/products/consensus/reviews

## 053 You.com

- evidence_level: primary_sources_ok
- url: https://you.com
- system_prompt_url: unknown
- sources:
  - https://you.com
  - https://about.you.com
  - https://www.producthunt.com/products/you-com
  - https://news.ycombinator.com/item?id=30562630
- complaint_sources:
  - https://www.producthunt.com/products/you-com
  - https://news.ycombinator.com/item?id=30562630

## 054 HyperWrite

- evidence_level: primary_sources_ok
- url: https://www.hyperwriteai.com
- system_prompt_url: unknown
- sources:
  - https://www.hyperwriteai.com
  - https://www.producthunt.com/products/hyperwrite
  - https://www.trustpilot.com/review/hyperwriteai.com
- complaint_sources:
  - https://www.producthunt.com/products/hyperwrite
  - https://www.trustpilot.com/review/hyperwriteai.com

## 055 Copy.ai GTM AI

- evidence_level: primary_sources_ok
- url: https://www.copy.ai
- system_prompt_url: unknown
- sources:
  - https://www.copy.ai
  - https://www.copy.ai/workflows
  - https://www.g2.com/products/copy-ai/reviews
- complaint_sources:
  - https://www.g2.com/products/copy-ai/reviews
  - https://www.g2.com/products/copy-ai/reviews

## 056 Anyword

- evidence_level: primary_sources_ok
- url: https://www.anyword.com
- system_prompt_url: unknown
- sources:
  - https://www.anyword.com
  - https://www.anyword.com/
  - https://www.g2.com/products/anyword/reviews
- complaint_sources:
  - https://www.g2.com/products/anyword/reviews
  - https://www.g2.com/products/anyword/reviews

## 057 Hex Magic AI

- evidence_level: primary_sources_ok
- url: https://hex.tech/product/magic-ai/
- system_prompt_url: unknown
- sources:
  - https://hex.tech/product/magic-ai/
  - https://www.g2.com/products/hex-technologies-hex/reviews
- complaint_sources:
  - https://www.g2.com/products/hex-technologies-hex/reviews
  - https://www.g2.com/products/hex-technologies-hex/reviews

## 058 Vanna

- evidence_level: primary_sources_ok
- url: https://github.com/vanna-ai/vanna
- system_prompt_url: https://github.com/vanna-ai/vanna/blob/main/src/vanna/core/system_prompt/default.py
- sources:
  - https://github.com/vanna-ai/vanna
  - https://vanna.ai/docs/
  - https://github.com/vanna-ai/vanna/blob/main/src/vanna/core/system_prompt/default.py
  - https://github.com/vanna-ai/vanna/issues/1103
  - https://github.com/vanna-ai/vanna/issues/1121
- complaint_sources:
  - https://github.com/vanna-ai/vanna/issues/1103
  - https://github.com/vanna-ai/vanna/issues/1121

## 059 Defog.ai

- evidence_level: primary_sources_ok
- url: https://defog.ai
- system_prompt_url: unknown
- sources:
  - https://defog.ai
  - https://github.com/defog-ai/sqlcoder
  - https://news.ycombinator.com/item?id=43015167
  - https://github.com/defog-ai/sqlcoder/issues
- complaint_sources:
  - https://news.ycombinator.com/item?id=43015167
  - https://github.com/defog-ai/sqlcoder/issues

## 060 Outerbase EZQL

- evidence_level: primary_sources_ok
- url: https://www.outerbase.com
- system_prompt_url: unknown
- sources:
  - https://www.outerbase.com
  - https://github.com/outerbase/studio
  - https://www.producthunt.com/products/outerbase
  - https://www.g2.com/products/outerbase/reviews
- complaint_sources:
  - https://www.producthunt.com/products/outerbase
  - https://www.g2.com/products/outerbase/reviews

## 061 OpenAI Swarm

- evidence_level: archived
- url: https://github.com/openai/swarm
- system_prompt_url: unknown
- sources:
  - https://github.com/openai/swarm
  - https://cookbook.openai.com/examples/orchestrating_agents
  - https://news.ycombinator.com/item?id=41878422
  - https://news.ycombinator.com/item?id=44856850
- complaint_sources:
  - https://news.ycombinator.com/item?id=41878422
  - https://news.ycombinator.com/item?id=44856850

## 062 MetaGPT

- evidence_level: primary_sources_ok
- url: https://github.com/FoundationAgents/MetaGPT
- system_prompt_url: https://github.com/FoundationAgents/MetaGPT/tree/main/metagpt/ext/stanford_town/prompts
- sources:
  - https://github.com/FoundationAgents/MetaGPT
  - https://docs.deepwisdom.ai
  - https://github.com/FoundationAgents/MetaGPT/issues/2007
  - https://github.com/FoundationAgents/MetaGPT/issues/2037
- complaint_sources:
  - https://github.com/FoundationAgents/MetaGPT/issues/2007
  - https://github.com/FoundationAgents/MetaGPT/issues/2037

## 063 CAMEL-AI

- evidence_level: primary_sources_ok
- url: https://github.com/camel-ai/camel
- system_prompt_url: https://github.com/camel-ai/camel/tree/master/camel/prompts
- sources:
  - https://github.com/camel-ai/camel
  - https://docs.camel-ai.org
  - https://github.com/camel-ai/camel/tree/master/camel/prompts
  - https://github.com/camel-ai/camel/issues/3385
  - https://github.com/camel-ai/camel/issues/4037
- complaint_sources:
  - https://github.com/camel-ai/camel/issues/3385
  - https://github.com/camel-ai/camel/issues/4037

## 064 Agno

- evidence_level: primary_sources_ok
- url: https://github.com/agno-agi/agno
- system_prompt_url: unknown
- sources:
  - https://github.com/agno-agi/agno
  - https://docs.agno.com
  - https://github.com/agno-agi/agno/issues/7965
  - https://github.com/agno-agi/agno/issues/7955
- complaint_sources:
  - https://github.com/agno-agi/agno/issues/7965
  - https://github.com/agno-agi/agno/issues/7955

## 065 Spellbook

- evidence_level: primary_sources_ok
- url: https://www.spellbook.legal
- system_prompt_url: unknown
- sources:
  - https://www.spellbook.legal
  - https://www.spellbook.legal/
  - https://www.g2.com/products/spellbook/reviews
- complaint_sources:
  - https://www.g2.com/products/spellbook/reviews
  - https://www.g2.com/products/spellbook/reviews

## 066 Hippocratic AI

- evidence_level: primary_sources_ok
- url: https://www.hippocraticai.com
- system_prompt_url: unknown
- sources:
  - https://www.hippocraticai.com
  - https://www.hippocraticai.com/safety
  - https://news.ycombinator.com/item?id=43254012
  - https://www.reddit.com/r/medicine/comments/1bktg9m/ai_in_healthcare/
- complaint_sources:
  - https://news.ycombinator.com/item?id=43254012
  - https://www.reddit.com/r/medicine/comments/1bktg9m/ai_in_healthcare/

## 067 Glass Health

- evidence_level: primary_sources_ok
- url: https://glass.health
- system_prompt_url: unknown
- sources:
  - https://glass.health
  - https://www.producthunt.com/products/glass-health
  - https://news.ycombinator.com/item?id=43254012
- complaint_sources:
  - https://www.producthunt.com/products/glass-health
  - https://news.ycombinator.com/item?id=43254012

## 068 11x.ai Alice

- evidence_level: primary_sources_ok
- url: https://www.11x.ai
- system_prompt_url: unknown
- sources:
  - https://www.11x.ai
  - https://www.reddit.com/r/sales/comments/1bxl6cu/ai_sdrs/
  - https://www.g2.com/categories/sales-engagement
- complaint_sources:
  - https://www.reddit.com/r/sales/comments/1bxl6cu/ai_sdrs/
  - https://www.g2.com/categories/sales-engagement

## 069 Artisan Ava

- evidence_level: primary_sources_ok
- url: https://www.artisan.co
- system_prompt_url: unknown
- sources:
  - https://www.artisan.co
  - https://www.producthunt.com/products/artisan-ai
  - https://www.reddit.com/r/sales/comments/1ggv4oh/artisan_ai_ads/
- complaint_sources:
  - https://www.reddit.com/r/sales/comments/1ggv4oh/artisan_ai_ads/
  - https://www.producthunt.com/products/artisan-ai

## 070 Mercor

- evidence_level: primary_sources_ok
- url: https://mercor.com
- system_prompt_url: unknown
- sources:
  - https://mercor.com
  - https://www.reddit.com/r/recruitinghell/comments/1bci6xg/ai_interviews/
  - https://news.ycombinator.com/item?id=41626076
- complaint_sources:
  - https://www.reddit.com/r/recruitinghell/comments/1bci6xg/ai_interviews/
  - https://news.ycombinator.com/item?id=41626076

## 071 Paradox Olivia

- evidence_level: primary_sources_ok
- url: https://www.paradox.ai
- system_prompt_url: unknown
- sources:
  - https://www.paradox.ai
  - https://www.paradox.ai/products
  - https://www.g2.com/products/paradox/reviews
- complaint_sources:
  - https://www.g2.com/products/paradox/reviews
  - https://www.g2.com/products/paradox/reviews

## 072 Numeric AI

- evidence_level: primary_sources_ok
- url: https://www.numeric.io
- system_prompt_url: unknown
- sources:
  - https://www.numeric.io
  - https://www.numeric.io/
  - https://www.g2.com/products/numeric/reviews
- complaint_sources:
  - https://www.g2.com/products/numeric/reviews
  - https://www.g2.com/products/numeric/reviews

## 073 Pry Financial

- evidence_level: legacy
- url: https://www.pry.co
- system_prompt_url: unknown
- sources:
  - https://www.pry.co
  - https://techcrunch.com/2022/04/19/brex-just-paid-90m-for-pry-financials-a-10-person-financial-planning-software-startup-and-heres-why/
  - https://www.producthunt.com/products/pry-financials
- complaint_sources:
  - https://techcrunch.com/2022/04/19/brex-just-paid-90m-for-pry-financials-a-10-person-financial-planning-software-startup-and-heres-why/
  - https://www.producthunt.com/products/pry-financials

## 074 EliseAI

- evidence_level: primary_sources_ok
- url: https://www.eliseai.com
- system_prompt_url: unknown
- sources:
  - https://www.eliseai.com
  - https://www.g2.com/products/eliseai/reviews
- complaint_sources:
  - https://www.g2.com/products/eliseai/reviews
  - https://www.g2.com/products/eliseai/reviews

## 075 Structurely

- evidence_level: primary_sources_ok
- url: https://www.structurely.com
- system_prompt_url: unknown
- sources:
  - https://www.structurely.com
  - https://www.g2.com/products/structurely/reviews
- complaint_sources:
  - https://www.g2.com/products/structurely/reviews
  - https://www.g2.com/products/structurely/reviews

## 076 LaVague

- evidence_level: primary_sources_ok
- url: https://github.com/lavague-ai/LaVague
- system_prompt_url: https://github.com/lavague-ai/LaVague/tree/main/lavague-qa/lavague/qa
- sources:
  - https://github.com/lavague-ai/LaVague
  - https://docs.lavague.ai
  - https://github.com/lavague-ai/LaVague/issues/561
  - https://github.com/lavague-ai/LaVague/issues/628
- complaint_sources:
  - https://github.com/lavague-ai/LaVague/issues/561
  - https://github.com/lavague-ai/LaVague/issues/628

## 077 Cresta AI Agent

- evidence_level: primary_sources_ok
- url: https://cresta.com
- system_prompt_url: unknown
- sources:
  - https://cresta.com
  - https://cresta.com/platform/
  - https://www.g2.com/products/cresta/reviews
- complaint_sources:
  - https://www.g2.com/products/cresta/reviews
  - https://www.g2.com/products/cresta/reviews

## 078 Kustomer AI Agents

- evidence_level: primary_sources_ok
- url: https://www.kustomer.com
- system_prompt_url: unknown
- sources:
  - https://www.kustomer.com
  - https://www.kustomer.com/ai/
  - https://www.g2.com/products/kustomer/reviews
- complaint_sources:
  - https://www.g2.com/products/kustomer/reviews
  - https://www.g2.com/products/kustomer/reviews

## 079 Humane AI Pin

- evidence_level: legacy
- url: https://humane.com
- system_prompt_url: unknown
- sources:
  - https://humane.com
  - https://news.ycombinator.com/item?id=40001414
  - https://news.ycombinator.com/item?id=45515915
- complaint_sources:
  - https://news.ycombinator.com/item?id=40001414
  - https://news.ycombinator.com/item?id=45515915

## 080 Character.AI

- evidence_level: primary_sources_ok
- url: https://character.ai
- system_prompt_url: unknown
- sources:
  - https://character.ai
  - https://blog.character.ai
  - https://news.ycombinator.com/item?id=45746844
  - https://news.ycombinator.com/item?id=41141112
- complaint_sources:
  - https://news.ycombinator.com/item?id=45746844
  - https://news.ycombinator.com/item?id=41141112

## 081 Replika

- evidence_level: primary_sources_ok
- url: https://replika.com
- system_prompt_url: unknown
- sources:
  - https://replika.com
  - https://news.ycombinator.com/item?id=34808774
  - https://news.ycombinator.com/item?id=44174078
- complaint_sources:
  - https://news.ycombinator.com/item?id=34808774
  - https://news.ycombinator.com/item?id=44174078

## 082 AI Dungeon

- evidence_level: primary_sources_ok
- url: https://aidungeon.com
- system_prompt_url: unknown
- sources:
  - https://aidungeon.com
  - https://news.ycombinator.com/item?id=21717022
  - https://news.ycombinator.com/item?id=21739879
  - https://news.ycombinator.com/item?id=26967683
- complaint_sources:
  - https://news.ycombinator.com/item?id=21739879
  - https://news.ycombinator.com/item?id=26967683

## 083 Inworld AI

- evidence_level: primary_sources_ok
- url: https://www.inworld.ai
- system_prompt_url: unknown
- sources:
  - https://www.inworld.ai
  - https://docs.inworld.ai
  - https://www.producthunt.com/products/inworld-ai
  - https://www.g2.com/products/inworld-ai/reviews
- complaint_sources:
  - https://www.producthunt.com/products/inworld-ai
  - https://www.g2.com/products/inworld-ai/reviews

## 084 Convai

- evidence_level: primary_sources_ok
- url: https://www.convai.com
- system_prompt_url: unknown
- sources:
  - https://www.convai.com
  - https://docs.convai.com
  - https://www.producthunt.com/products/convai
- complaint_sources:
  - https://www.producthunt.com/products/convai
  - https://www.producthunt.com/products/convai

## 085 Suno

- evidence_level: primary_sources_ok
- url: https://suno.com
- system_prompt_url: unknown
- sources:
  - https://suno.com
  - https://www.producthunt.com/products/suno-ai
  - https://news.ycombinator.com/item?id=40741197
- complaint_sources:
  - https://news.ycombinator.com/item?id=40741197
  - https://www.producthunt.com/products/suno-ai

## 086 LlamaIndex

- evidence_level: primary_sources_ok
- url: https://github.com/run-llama/llama_index
- system_prompt_url: unknown
- sources:
  - https://github.com/run-llama/llama_index
  - https://docs.llamaindex.ai
  - https://github.com/run-llama/llama_index/issues/21666
  - https://github.com/run-llama/llama_index/issues/19841
- complaint_sources:
  - https://github.com/run-llama/llama_index/issues/21666
  - https://github.com/run-llama/llama_index/issues/19841

## 087 Haystack

- evidence_level: primary_sources_ok
- url: https://github.com/deepset-ai/haystack
- system_prompt_url: unknown
- sources:
  - https://github.com/deepset-ai/haystack
  - https://docs.haystack.deepset.ai
  - https://github.com/deepset-ai/haystack/issues/11387
  - https://github.com/deepset-ai/haystack/issues/11266
- complaint_sources:
  - https://github.com/deepset-ai/haystack/issues/11387
  - https://github.com/deepset-ai/haystack/issues/11266

## 088 Semantic Kernel

- evidence_level: primary_sources_ok
- url: https://github.com/microsoft/semantic-kernel
- system_prompt_url: unknown
- sources:
  - https://github.com/microsoft/semantic-kernel
  - https://learn.microsoft.com/en-us/semantic-kernel/
  - https://github.com/microsoft/semantic-kernel/issues/13647
  - https://github.com/microsoft/semantic-kernel/issues/14006
- complaint_sources:
  - https://github.com/microsoft/semantic-kernel/issues/13647
  - https://github.com/microsoft/semantic-kernel/issues/14006

## 089 PydanticAI

- evidence_level: primary_sources_ok
- url: https://github.com/pydantic/pydantic-ai
- system_prompt_url: unknown
- sources:
  - https://github.com/pydantic/pydantic-ai
  - https://ai.pydantic.dev
  - https://github.com/pydantic/pydantic-ai/issues/5730
  - https://github.com/pydantic/pydantic-ai/issues/5671
- complaint_sources:
  - https://github.com/pydantic/pydantic-ai/issues/5730
  - https://github.com/pydantic/pydantic-ai/issues/5671

## 090 Mastra

- evidence_level: primary_sources_ok
- url: https://github.com/mastra-ai/mastra
- system_prompt_url: unknown
- sources:
  - https://github.com/mastra-ai/mastra
  - https://mastra.ai/docs
  - https://github.com/mastra-ai/mastra/issues/16468
  - https://github.com/mastra-ai/mastra/issues/16992
- complaint_sources:
  - https://github.com/mastra-ai/mastra/issues/16468
  - https://github.com/mastra-ai/mastra/issues/16992

## 091 Qwen-Agent

- evidence_level: primary_sources_ok
- url: https://github.com/QwenLM/Qwen-Agent
- system_prompt_url: https://github.com/QwenLM/Qwen-Agent/tree/main/qwen_agent
- sources:
  - https://github.com/QwenLM/Qwen-Agent
  - https://qwen.readthedocs.io
  - https://github.com/QwenLM/Qwen-Agent/issues/768
  - https://github.com/QwenLM/Qwen-Agent/issues/841
- complaint_sources:
  - https://github.com/QwenLM/Qwen-Agent/issues/768
  - https://github.com/QwenLM/Qwen-Agent/issues/841

## 092 XAgent

- evidence_level: primary_sources_ok
- url: https://github.com/OpenBMB/XAgent
- system_prompt_url: https://github.com/OpenBMB/XAgent/tree/main/assets
- sources:
  - https://github.com/OpenBMB/XAgent
  - https://github.com/OpenBMB/XAgent/issues/373
  - https://github.com/OpenBMB/XAgent/issues/402
- complaint_sources:
  - https://github.com/OpenBMB/XAgent/issues/373
  - https://github.com/OpenBMB/XAgent/issues/402

## 093 AgentScope

- evidence_level: primary_sources_ok
- url: https://github.com/agentscope-ai/agentscope
- system_prompt_url: https://github.com/agentscope-ai/agentscope/tree/main/src/agentscope
- sources:
  - https://github.com/agentscope-ai/agentscope
  - https://doc.agentscope.io
  - https://github.com/agentscope-ai/agentscope/issues/1282
  - https://github.com/agentscope-ai/agentscope/issues/1405
- complaint_sources:
  - https://github.com/agentscope-ai/agentscope/issues/1282
  - https://github.com/agentscope-ai/agentscope/issues/1405

## 094 DB-GPT

- evidence_level: primary_sources_ok
- url: https://github.com/eosphoros-ai/DB-GPT
- system_prompt_url: https://github.com/eosphoros-ai/DB-GPT/tree/main/packages/dbgpt-core/src/dbgpt/core
- sources:
  - https://github.com/eosphoros-ai/DB-GPT
  - https://docs.dbgpt.site
  - https://github.com/eosphoros-ai/DB-GPT/issues/2609
  - https://github.com/eosphoros-ai/DB-GPT/issues/2342
- complaint_sources:
  - https://github.com/eosphoros-ai/DB-GPT/issues/2609
  - https://github.com/eosphoros-ai/DB-GPT/issues/2342

## 095 Langchain-Chatchat

- evidence_level: primary_sources_ok
- url: https://github.com/chatchat-space/Langchain-Chatchat
- system_prompt_url: https://github.com/chatchat-space/Langchain-Chatchat/tree/master/libs/chatchat-server/chatchat/server/agent/tools_factory
- sources:
  - https://github.com/chatchat-space/Langchain-Chatchat
  - https://github.com/chatchat-space/Langchain-Chatchat/issues/5475
  - https://github.com/chatchat-space/Langchain-Chatchat/issues/5467
- complaint_sources:
  - https://github.com/chatchat-space/Langchain-Chatchat/issues/5475
  - https://github.com/chatchat-space/Langchain-Chatchat/issues/5467

## 096 AutoGPT Classic

- evidence_level: legacy
- url: https://github.com/Significant-Gravitas/AutoGPT
- system_prompt_url: https://github.com/Significant-Gravitas/AutoGPT/blob/master/AGENTS.md
- sources:
  - https://github.com/Significant-Gravitas/AutoGPT
  - https://news.ycombinator.com/item?id=35413054
  - https://news.ycombinator.com/item?id=35562821
  - https://github.com/Significant-Gravitas/AutoGPT/issues/12700
- complaint_sources:
  - https://news.ycombinator.com/item?id=35562821
  - https://github.com/Significant-Gravitas/AutoGPT/issues/12700

## 097 SuperAGI

- evidence_level: legacy
- url: https://github.com/TransformerOptimus/SuperAGI
- system_prompt_url: https://github.com/TransformerOptimus/SuperAGI/blob/main/superagi/agent/prompts/superagi.txt
- sources:
  - https://github.com/TransformerOptimus/SuperAGI
  - https://github.com/TransformerOptimus/SuperAGI/blob/main/superagi/agent/prompts/superagi.txt
  - https://github.com/TransformerOptimus/SuperAGI/issues/1373
  - https://github.com/TransformerOptimus/SuperAGI/issues/1292
- complaint_sources:
  - https://github.com/TransformerOptimus/SuperAGI/issues/1373
  - https://github.com/TransformerOptimus/SuperAGI/issues/1292

## 098 Continue

- evidence_level: primary_sources_ok
- url: https://github.com/continuedev/continue
- system_prompt_url: https://github.com/continuedev/continue/blob/main/core/llm/defaultSystemMessages.ts
- sources:
  - https://github.com/continuedev/continue
  - https://docs.continue.dev
  - https://github.com/continuedev/continue/blob/main/core/llm/defaultSystemMessages.ts
  - https://github.com/continuedev/continue/issues/12431
  - https://github.com/continuedev/continue/issues/8258
- complaint_sources:
  - https://github.com/continuedev/continue/issues/12431
  - https://github.com/continuedev/continue/issues/8258

## 099 v0

- evidence_level: leaked
- url: https://v0.dev
- system_prompt_url: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/v0%20Prompts%20and%20Tools/Prompt.txt
- sources:
  - https://v0.dev
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/v0%20Prompts%20and%20Tools/Tools.json
  - https://news.ycombinator.com/item?id=39096128
  - https://news.ycombinator.com/item?id=37614322
- complaint_sources:
  - https://news.ycombinator.com/item?id=39096128
  - https://news.ycombinator.com/item?id=37614322

## 100 MultiOn Agent Q

- evidence_level: primary_sources_ok
- url: https://www.multion.ai
- system_prompt_url: unknown
- sources:
  - https://www.multion.ai
  - https://news.ycombinator.com/item?id=41252306
  - https://news.ycombinator.com/item?id=41255843
- complaint_sources:
  - https://news.ycombinator.com/item?id=41252306
  - https://news.ycombinator.com/item?id=41255843
