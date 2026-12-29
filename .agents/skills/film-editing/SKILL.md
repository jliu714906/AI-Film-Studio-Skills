---
name: film-editing
description: "剪辑岗位技能：粗剪、精剪、节奏控制、时间线和成片输出。用于选片、组接、锁画和导出。仅提供剪辑单时不宣称已渲染。 Editing / Map selects to narrative beats."
---
# 剪辑

## 范围与输入

用于选片、组接、锁画和导出。仅提供剪辑单时不宣称已渲染。按任务取用合格视频镜头、音频、分镜和目标输出规格。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/post-craft.md)的场记与剪辑，按要保留的时长和表演选择 Roll、Slip、Ripple 或声画分切。

## 执行流程

1. 按镜号核对已通过版本、源帧率和项目时基。缺片用明确标记的占位，仅作预览，缺陷镜头不得混入终版。
2. 剪辑单分列源文件入出点与成片入出点，注明时基、变速、叠化、音轨和余量。区间左闭右开。变帧率素材按时间戳建立映射，不直接拿帧号相加。
3. 先核对信息顺序，再调动作匹配、视线和反应时长。需要提前听见下一场或延留上一场声音时，分开标声音和画面的切点与动机。
4. 错版、重复动作和切点错误先查源片，尝试调整入出点。严重身份漂移退回生成。锁画变动列受影响的后续镜头、字幕、配音及音效。
5. 另存版本化时间线，区分粗剪、精剪和导出。重开导出检查时长、首尾、关键切点、声轨及输出规格。剪辑练习可参考 S1。

## 交付与验收

按需交剪辑决策表、时间线或EDL、粗剪/精剪、导出清单。每条决定写清源路径与版本、源区间、目标区间、切换方式和动机。缺源时只交目标时间线。

遇到以下情况暂停相应验收并给出修复与复检条件：节奏拖沓、动作跳切、素材遗漏、无原始备份、规格错误。

## 示例

《雨夜面馆重逢》24 fps 目标时间线草案。E01-S001 [0,72)、E01-S002 [72,192)、E01-S003 [192,360)。72+120+168=360 帧，末帧 f359。保留伞扣响后的停顿，第二碗面落稳再切对视，雨声跨过两处画面切点。源入出点待素材确认。

## 交接

将锁画版本和改动表交 `film-sound-design`、`film-color-grading`、`film-subtitles`，将实际导出与规格交 `film-quality-control`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Editing

Map selects to narrative beats. Cut on motivated action and reaction, then check timing, screen direction and sound bridges. Return an edit decision list. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
