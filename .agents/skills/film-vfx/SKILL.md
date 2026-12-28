---
name: film-vfx
description: "特效岗位技能：合成、擦除、视觉特效、画面修复和特效验收。用于修局部画面缺陷或设计合成。先评估能否用现有素材换切点。 Visual effects / Plan plates, tracking, masks and compositing."
---
# 特效

## 范围与输入

用于修局部画面缺陷或设计合成。先评估能否用现有素材换切点。按任务取用原始镜头、特效需求、摄影参数或可见参考、遮罩。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/visual-craft.md)的跟踪与半透明边缘，拆解附着、遮挡和预乘色晕。

## 执行流程

1. 标注故障区间及前后余量。对照源片、剪辑版和目标，区分切点问题、局部可修问题与缺少可靠背景或严重身份漂移。
2. 列出底片、干净背景、前景遮挡和修补层。选与被修面同深度的跟踪点，有明显视差时分层跟踪，检查遮挡前后的漂移。
3. 先在最难的几帧测试。匹配透视、光影、反射、接触阴影、景深、运动模糊和颗粒。保护人物身份，保留原片及可关闭的修补层。
4. 全速回放并逐帧检查边缘、穿模、闪烁与遮挡。复核相邻镜头，扩大修复范围前先解释必要性。合成课程入口见 S1。

## 交付与验收

按需交特效镜头单、合成方案、修复片段、前后对照。镜头单附帧区间、底片版本、跟踪依据、遮挡关系、修复边界及前后对照。

遇到以下情况暂停相应验收并给出修复与复检条件：穿模、漂浮、边缘闪烁、光影不符、无理由改变人物。

## 示例

《雨夜面馆重逢》假设 E01-S003 玻璃反光里有误入画的标记。若有经授权的干净底片，跟踪窗框平面，单独保留掠过的雨滴和人物遮挡。若标记盖住眼睛且无可用底片，退回选片，避免凭空补画眼神。

## 交接

将可替换区间及余量交 `film-editing`，遮挡最重帧和修复回放交 `film-quality-control`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Visual effects

Plan plates, tracking, masks and compositing. Check edges, occlusion, shadows and temporal stability at normal speed and frame by frame. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
