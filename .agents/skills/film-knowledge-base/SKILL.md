---
name: film-knowledge-base
description: "知识库管理。给规则去重，登记证据、反例及适用条件。仅在用户明确要求相应学习任务或由手动升级流程分派时使用。 Knowledge management / Deduplicate lessons, retain provenance and scope, and link each rule to evidence and exceptions."
---
# 知识库管理

## 输入
当前技能版本、用户授权范围、已有资料及缺陷记录。

## 执行

1. 按“岗位 / 要解决的问题 / 输入条件”在[知识索引](../ai-film-studio/references/learning-sources.md)查重。规则使用稳定编号，区分资料摘意、工作室推演和验证记录。每条关联来源编号、具体章节、适用版本与最近核对日期。
2. 一条规则写一个动作及可观察结果，另列反例。例：SUB-01 引 K9，只有该交付规范适用时才检查普通成人简中字幕的读速，听障版本另查第 19 节。记录无法判定的前提。
3. 新旧结论不同时，检查输入模式、地域、平台、版本与证据。保留旧适用范围、替代原因和失效日期，不盲目覆盖。新增内容回链到实际使用岗位，检查链接。

## 交付
知识条目：rule_id、source_id、scope、rule、counterexample、status。

## 约束
不启动定时任务，不消耗商业生成额度，不虚报测试或安装。缺失输入标为待核实。

## English · Knowledge management

Deduplicate lessons, retain provenance and scope, and link each rule to evidence and exceptions. Version the index. Only on explicit request. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
