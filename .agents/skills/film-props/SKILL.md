---
name: film-props
description: "道具岗位技能：设计与管理关键道具、手持物品及状态连戏。用于关键物件设计和持物、开合、交接状态。跨镜证据比对交场记。 Props / Assign prop IDs and record owner, hand, orientation, condition and changes at each cut."
---
# 道具

## 范围与输入

用于关键物件设计和持物、开合、交接状态。跨镜证据比对交场记。按任务取用剧本场次、场景图、人物动作、道具剧情功能。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/story-craft.md)的第 6 节，遮去道具检查会丢失哪条信息，再核对归属与状态。

## 执行流程

1. 区分推动剧情的关键道具与背景陈设。按编号登记尺寸、材质、文字朝向、数量、损耗、年代和参考版本。
2. 逐镜记物主、持有人、身体左右手、画面方向、支撑面和起止位置。区分被遮挡与已离场，记录何时再次可见。
3. 对开合、拾取和转交标接触、承重、松开与落稳。若两手交接，接收方先握住再让原持有人放手。无剧情原因不得改变道具状态。
4. 发生错位先查前一可见镜头和当前入点，再查动作中段。仅更新受影响的参考版本，并列出沿用该状态的镜头。

## 交付与验收

按需交道具资产表、状态台账、交接动作卡。按「道具 ID、镜号、前态、变化事件、后态、下一次可见、证据」逐条登记。

遇到以下情况暂停相应验收并给出修复与复检条件：道具瞬移、左右手错误、数量变化、文字或年代错误。

## 示例

《雨夜面馆重逢》P01 草案。E01-S001 林岚右手握深蓝伞柄，左手收伞，约 f50 伞扣响。E01-S002 店内切到碗，P01 画外沿用收拢状态。E01-S003 再见时仍在林岚右手。若伞换手且无交接，先核对有无整镜翻转。

## 交接

尺寸冲突交 `film-art-direction`。把状态链交 `film-continuity`，把承重点与禁止变化项交 `film-generation`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Props

Assign prop IDs and record owner, hand, orientation, condition and changes at each cut. Flag impossible transfers. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
