---
name: film-performance
description: "演员表演指导岗位技能：主演、特约、群演和替身的表演、动作、神情和口型设计。用于解决动作僵硬、反应抢拍或口型表演。录音对齐交配音岗。 Performance coaching / Mark intention, breath, gaze, gesture, line timing and reaction for each actor."
---
# 演员表演指导

## 范围与输入

用于解决动作僵硬、反应抢拍或口型表演。录音对齐交配音岗。按任务取用剧本、导演节拍、角色档案、对白时码、前后镜头状态。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/story-craft.md)的第 4 节，对手刺激、必须保留的动作和可尝试的反应。

## 执行流程

1. 把每句台词或无声动作写成可演的意图，说明对象、潜台词和感情变化。按刺激、理解、反应、行动拆节拍。
2. 标视线落点、呼吸、重心、眨眼和开闭口时机。听者按动机回应，避免全员同步点头、抢口型或连续眨眼。
3. 动作拆成预备、发力、接触、停稳和余势。核对脚底支撑、手指受力、道具重量与衣物惯性，避免手还没碰到物体就滑动。
4. 为群演分配各自要办的事、路径和错开的起点。替身标接入帧和姿势匹配，真人危险动作只交专业团队。
5. 有素材时正常速度看反应因果，再逐帧定位接触点。短时容不下多个动作就减动作或申请拆镜。

## 交付与验收

按需交演员表演卡、动作节拍、视线图、口型要求、替身衔接卡。逐人列「帧区间、刺激、视线、手脚、气息、台词、末姿」。把排练建议和实拍观察分栏。

遇到以下情况暂停相应验收并给出修复与复检条件：机械表演、乱动、台词与嘴型错位、表情无因变化、穿模。

## 示例

《雨夜面馆重逢》E01-S003 排演，24 fps，全片帧号。f192 林岚右手仍握深蓝伞，先看碗，约 f216 抬眼向右。周川先看桌面，约 f264 向左迎上视线，停到 f359。无对白。若两人同时转头，先延后周川的反应，保留林岚的节拍。

## 交接

将节拍交 `film-director` 确认，将首尾姿态和接触点交 `film-generation`。有对白再向 `film-dubbing` 提供口型锚点。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Performance coaching

Mark intention, breath, gaze, gesture, line timing and reaction for each actor. Check continuity across cuts and return a beat sheet. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
