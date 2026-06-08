# Guarded Business Workflow Diagnostic

## Goal

Diagnose whether `guarded_business_workflow` is a true base architecture pattern or should be demoted to a modifier.

Input sources:

- `reverse_case_eval_results.jsonl`
- `architecture_patterns.yaml`
- `architecture_modifiers.yaml`
- 100 reverse-eval cases from `agents_db_full_100.yaml`

## Summary

Guarded ground-truth cases inspected: 29.

Current advisor top-1 base distribution on those cases:

- `observe_act_loop`: 22
- `structured_data_pipeline`: 3
- `plan_retrieve_synthesize`: 3
- `guarded_business_workflow`: 1

Human reclassification:

- `advisor_base_plus_guarded_is_correct`: 23
- `ambiguous`: 6
- `ground_truth_guarded_base_is_correct`: 0

Recommended new base distribution:

- `observe_act_loop`: 17
- `structured_data_pipeline`: 9
- `plan_retrieve_synthesize`: 3

## Conclusion

Delete `guarded_business_workflow` as a base architecture pattern.

Keep the concept, but model it as the existing `guarded` modifier. The reviewed cases do need approval gates, escalation paths, audit logs, reviewer context, and responsibility boundaries. They do not share one distinct top-level control-flow shape. Instead, they split cleanly across existing base patterns:

- Support, recruiting chat, property leasing, writing/editor workflows: `observe_act_loop + guarded`
- Legal, clinical reasoning, professional research/drafting: `plan_retrieve_synthesize + guarded`
- GTM enrichment, financial close, forecasting, scoring/matching: `structured_data_pipeline + guarded`

The current `guarded_business_workflow` base mixes two different dimensions:

- control flow: pipeline / observe-act / retrieve-synthesize
- governance: human gate / audit / escalation / responsibility transfer

That mix explains the reverse-eval failure: the advisor often chose a more precise control-flow base, while the ground truth expected a governance wrapper as the base.

## Case-Level Diagnosis

| case_id | user_need_summary | ground_truth_base | advisor_top1_base | advisor_top1_modifiers | advisor_top2_base | does_advisor_include_guarded_modifier | human_judgment | recommended_new_base | notes |
|---|---|---|---|---|---|---:|---|---|---|
| 008 | Intercom Fin: use help docs to handle first-line support questions | guarded_business_workflow | observe_act_loop | - | plan_retrieve_synthesize | false | advisor_base_plus_guarded_is_correct | observe_act_loop | Support conversation changes after each customer turn; guarded is for handoff/action approval. |
| 009 | Decagon: handle frequent support requests and route complex requests to humans or system flows | guarded_business_workflow | observe_act_loop | - | guarded_business_workflow | false | advisor_base_plus_guarded_is_correct | observe_act_loop | Same support automation shape; gate belongs on workflow actions and escalation. |
| 010 | Lindy: connect email, meetings, CRM updates, and reminders into an assistant | guarded_business_workflow | observe_act_loop | guarded | observe_act_loop | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Cross-app assistant needs action approval/sandboxing, but the loop is the base. |
| 014 | Jasper Agents: turn brand assets into publishable marketing copy and campaign assets | guarded_business_workflow | structured_data_pipeline | - | observe_act_loop | false | advisor_base_plus_guarded_is_correct | structured_data_pipeline | Content workflow is staged generation/rewrite/reuse; approval is before publishing or handoff. |
| 021 | Harvey: legal research and first drafts around matters and contracts | guarded_business_workflow | plan_retrieve_synthesize | guarded | observe_act_loop | true | advisor_base_plus_guarded_is_correct | plan_retrieve_synthesize | Legal work is evidence retrieval and drafting with lawyer review. |
| 022 | Claygent / Clay: enrich a company/contact table into an outbound sales list | guarded_business_workflow | structured_data_pipeline | - | plan_retrieve_synthesize | false | advisor_base_plus_guarded_is_correct | structured_data_pipeline | Lead enrichment is table/record processing; guarded applies to sync/outreach decisions. |
| 035 | Sierra: customer support voice/chat agent for knowledge lookup and business workflows | guarded_business_workflow | observe_act_loop | - | observe_act_loop | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Voice/chat support is conversation-state observe-act with escalation. |
| 036 | Ada AI Agent: resolve repeated support issues and reduce manual tickets | guarded_business_workflow | observe_act_loop | - | plan_retrieve_synthesize | false | advisor_base_plus_guarded_is_correct | observe_act_loop | Customer support flow is dynamic per customer reply; gate is exception/handoff. |
| 037 | Zendesk AI Agents: handle first-line support inside Zendesk tickets | guarded_business_workflow | observe_act_loop | guarded | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Ticket updates and routing are actions inside a support loop. |
| 038 | Forethought AI Agent: solve repeated tickets and assist human agents | guarded_business_workflow | observe_act_loop | - | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Ticket solving/triage is an observe-act loop with escalation. |
| 046 | Lex: continue, rewrite, and critique text inside a document editor | guarded_business_workflow | observe_act_loop | - | observe_act_loop | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Editor interaction is document-state observe-act; user acceptance is the gate. |
| 047 | Sudowrite: help fiction authors draft, rewrite, brainstorm, and expand chapters | guarded_business_workflow | observe_act_loop | - | observe_act_loop | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Creative drafting remains interactive document generation, not a separate guarded base. |
| 050 | CoCounsel: legal research, document review, drafting, and citation checking | guarded_business_workflow | plan_retrieve_synthesize | guarded | observe_act_loop | true | advisor_base_plus_guarded_is_correct | plan_retrieve_synthesize | Legal research/review needs citations and professional approval. |
| 054 | HyperWrite: writing and browser assistant for generation, rewriting, and web tasks | guarded_business_workflow | observe_act_loop | sandboxed | observe_act_loop | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Browser/document assistant is observe-act plus sandbox/approval for actions. |
| 055 | Copy.ai GTM AI: break GTM processes into AI content and data-processing steps | guarded_business_workflow | structured_data_pipeline | - | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | structured_data_pipeline | GTM workflow is staged data/content pipeline; gate applies to publication/CRM effects. |
| 056 | Anyword: generate variants and use predictive scores to choose marketing copy | guarded_business_workflow | observe_act_loop | - | structured_data_pipeline | false | ambiguous | structured_data_pipeline | Predictive copy scoring is closer to structured/calibrated pipeline than observed loop. |
| 065 | Spellbook: review contracts in Word and generate replacement clauses | guarded_business_workflow | observe_act_loop | guarded | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Word contract add-in acts on document state; legal responsibility adds guardrails. |
| 066 | Hippocratic AI: non-diagnostic patient follow-up and care reminders by voice | guarded_business_workflow | observe_act_loop | - | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Patient follow-up is dialogue/action loop with clinical escalation gates. |
| 067 | Glass Health: turn clinical cases into differential diagnosis and plan drafts | guarded_business_workflow | plan_retrieve_synthesize | - | observe_act_loop | false | advisor_base_plus_guarded_is_correct | plan_retrieve_synthesize | Clinical reasoning draft is retrieve/synthesize plus doctor review. |
| 068 | 11x.ai Alice: automate SDR lead research, personalized outreach, and CRM updates | guarded_business_workflow | observe_act_loop | guarded | structured_data_pipeline | true | ambiguous | structured_data_pipeline | Outbound SDR has both campaign pipeline and inbox loop; structured pipeline is better default for the case card. |
| 069 | Artisan Ava: run outbound sales campaigns with lead lists, personalization, and follow-up | guarded_business_workflow | observe_act_loop | guarded | guarded_business_workflow | true | ambiguous | structured_data_pipeline | Outbound campaign automation is a staged pipeline with guarded sending/CRM updates. |
| 070 | Mercor: screen candidates and match them to roles with AI interviews and scores | guarded_business_workflow | observe_act_loop | guarded | structured_data_pipeline | true | ambiguous | structured_data_pipeline | Recruiting evaluation is structured extraction/scoring with human final decision; interview loop is a subflow. |
| 071 | Paradox Olivia: chat with candidates, answer process questions, and schedule interviews | guarded_business_workflow | observe_act_loop | - | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Recruiting chat/scheduling is conversation-state observe-act with human hiring gate. |
| 072 | Numeric AI: explain account fluctuations and track accounting close tasks | guarded_business_workflow | guarded_business_workflow | guarded | structured_data_pipeline | true | ambiguous | structured_data_pipeline | Finance close is the strongest old guarded-base example, but still decomposes into structured records/tasks plus gate/audit. |
| 073 | Pry Financial: model runway, cash flow, budgets, and financial scenarios | guarded_business_workflow | observe_act_loop | - | structured_data_pipeline | false | ambiguous | structured_data_pipeline | Forecasting/modeling is structured financial pipeline; review/audit is a modifier. |
| 074 | EliseAI: follow up leasing leads, schedule tours, and handle resident requests | guarded_business_workflow | observe_act_loop | guarded | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Leasing conversations and scheduling are observe-act with approval/escalation for sensitive cases. |
| 075 | Structurely: follow up and qualify real-estate leads, then schedule next steps | guarded_business_workflow | observe_act_loop | guarded | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | Lead conversation and appointment setting are observe-act with handoff gates. |
| 077 | Cresta AI Agent: automate contact-center conversations, assist agents, QA, and summarize | guarded_business_workflow | observe_act_loop | - | guarded_business_workflow | false | advisor_base_plus_guarded_is_correct | observe_act_loop | Contact center conversation/assist/summary is observe-act with QA/escalation. |
| 078 | Kustomer AI Agents: combine CRM history and support automation to reduce repeated requests | guarded_business_workflow | observe_act_loop | guarded | guarded_business_workflow | true | advisor_base_plus_guarded_is_correct | observe_act_loop | CRM support flow is observe-act with ticket/action gating. |

## Recommendation

Retire `guarded_business_workflow` from `architecture_patterns.yaml` as a base pattern.

Migration plan for a later task:

1. Remove `guarded_business_workflow` from the base pattern list.
2. Keep `guarded` in `architecture_modifiers.yaml` and strengthen it as the canonical place for approval gates, audit trails, escalation, and responsibility transfer.
3. Remove `guarded_business_workflow` from `applies_to_patterns` in modules, replacing it with the concrete bases that actually carry the control flow.
4. Update reverse-eval expected labels for P-04, P-07, P-11, and P-12 from `guarded_business_workflow` to base-plus-modifier expectations.
5. Re-run reverse eval and report both base accuracy and modifier accuracy separately.
