---
name: film-continuity
description: "场记岗位技能：镜头记录、穿帮检查、场次与跨镜头连续性。用于查穿帮、核对动作衔接或追溯版本。道具设计交道具岗，整片放行交质检。 Continuity / Compare incoming and outgoing frames for eyelines, gestures, props, wardrobe and geography."
---
# 场记

## 范围与输入

用于查穿帮、核对动作衔接或追溯版本。道具设计交道具岗，整片放行交质检。按任务取用冻结剧本、角色场景道具资产、镜头计划和候选视频。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/post-craft.md)的场记与剪辑，区分空间、动作相位和情绪节奏，回查最后可见状态。

## 执行流程

1. 按剧情时间建表，另列拍摄顺序、镜号、素材版本与剪辑入出点。计划、实际可见和不可判分栏。
2. 逐镜记录人物位置、视线目标、手势、动作阶段、台词、服化、道具、陈设、光源及故事时间。区分角色身体左右、画面左右和镜面反射。
3. 在零起点、出帧不含的时间线上，比较切点前一帧和切点帧，播放动作前后。遮挡时查最后及下次可见帧。跳时、换装、交接等变化需有剧情依据。
4. 先确认轴线和视线目标。明确的叙事意图配合重定位镜头或镜内越轴可成立，不能把所有跨轴都判错。
5. 定位首个异常帧，比较源片和成片。源片正常先查选版、镜像和切点。修复后复核相邻两个切点，必要时追到下一次道具可见处。

## 交付与验收

按需交场记表、连戏台账、穿帮报告、复检关闭单。每行列出前后镜号和版本、时码、期望、所见、差异依据、责任岗和复检证据。仅有分镜时交预检风险。

遇到以下情况暂停相应验收并给出修复与复检条件：人物变脸、家具位移、道具状态不连贯、重复镜号。

## 示例

《雨夜面馆重逢》预检。先比 E01-S001 / E01-S002 的 f71→72，再比 E01-S002 / E01-S003 的 f191→192。中间镜看不到 P01，另比收伞后最后可见帧与再入画帧。若林岚换手且无交接，标 P1 待查。镜头计划无法证明原片有穿帮。

## 交接

意图不清交 `film-director`，选版或镜像问题交 `film-editing`，源片错误交 `film-generation`。将差异与新版复检证据交 `film-quality-control`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Continuity

Compare incoming and outgoing frames for eyelines, gestures, props, wardrobe and geography. Record deviations by shot and time. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
