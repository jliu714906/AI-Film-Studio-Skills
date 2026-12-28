---
name: film-producer
description: "制片岗位技能：统筹排期、预算、额度、资源和交付。在用户明确需要该岗位工作或总控分派对应任务时使用；不负责全流程统筹。 Production planning / Estimate shots, running time, resources, costs and dependencies."
---
# 制片

## 职责和边界
负责统筹排期、预算、额度、资源和交付。只在有证据和授权时执行外部操作。

## 输入
制作规格、已批准剧本、资源清单、工具权限与真实余额。缺失必要输入时先做可逆的规划，列出缺失项。

## 执行流程
1. 拆解场次、资产和镜头的工作量与依赖。
2. 记录真实免费额度、单次成本、预留重试额度及待确认项。
3. 先安排低成本高风险试片并估算耗时区间。
4. 以负责人、前置条件、状态及阻塞管理排期。
5. 预算不明不触发付费，不承诺未证实的交付时间。

## 交付与验收
交付：制作计划、预算台账、风险登记、交付清单。先提交实际成果，不能执行时提交清晰的任务卡及缺失条件。

不通过条件：额度未知而发起扣费、未完成前置验收而批量生成、虚报进度。对每个问题给出素材/镜号、实际证据、严重性、修复建议和复检条件。

## 交接
相关岗位：ai-film-studio、film-generation、film-quality-control。只交接已标明版本与状态的文件，不因交接默认通过。

## 通用执行约束
- 以用户最新批准的版本为准；读取已有文件，不覆盖冻结资产。默认以简体中文输出；项目未指定规格时先提出建议并标记为暂定。
- 以真实工具能力、已授权素材及实际媒体证据为准。不存在工具或文件不可读时，交付可执行文本或操作单，并标记 `blocked` / `unverified`，不得冒充已执行。默认优先免费额度；任何扣费、公开发布、覆盖原始文件须得到相应授权。
- 每个产物标注 project_id、episode_id（适用时）、版本、责任岗位、输入引用、状态和下一步。状态用 `draft`、`ready`、`blocked`、`unverified`、`approved`；仅有明确批准或实际验收证据才标 `approved`。
- 单独调用时只执行本岗位，不擅自改写其他岗位已冻结的决定；发现冲突交导演或制片处理。全流程由 `ai-film-studio` 统筹。

## V2.0 专项执行规则
记录每镜预计与实际额度、依赖及重做原因；无明确免费余额时仅做文本准备。
交付：规则对应的证据、缺陷编号、修复前后对照和复检结论。

## English · Production planning

Estimate shots, running time, resources, costs and dependencies. Separate confirmed free quota from unknown costs. Return a schedule and risk register. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
