---
name: film-cinematography
description: "摄影岗位技能：构图、景别、焦段意图、机位、运镜和镜头匹配。用于把导演的分镜落实为能拍的机位与焦点方案。光源设计交灯光。 Cinematography / Specify scale, lens intent, height, movement, focus and screen axis."
---
# 摄影

## 范围与输入

用于把导演的分镜落实为能拍的机位与焦点方案。光源设计交灯光。按任务取用分镜、场景空间基准、角色位置、视觉规格。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/visual-craft.md)的透视与移焦，区分换焦距与换机位，按人物反应设计焦点。

## 执行流程

1. 先指定画幅、视点和观众必须看清的细节。按景别、机位高度、主体距离和视角安排透视与画面留白，焦距标等效基准或直接给视角。
2. 在平面图画出两人连线、机位所在侧、视线高度、移动方向及出入画边缘。跨轴时给出重新建立位置关系的镜头或连续运动。
3. 写出运镜起止位置、耗时、动机、焦点转移及前后遮挡。做一次固定机位对照，若信息一样清楚则简化运动。
4. 核对画幅裁切、字幕空间、景深和剪辑余量。样片检查稳定性、运动惯性、畸变及主体清晰度。生成模型无法保证精确焦距时按可见构图验收。

## 交付与验收

按需交摄影分镜、机位表、镜头卡、构图检查。机位表对每镜注明轴线侧、起止构图、焦点、持续帧数、遮挡风险及替代方案。

遇到以下情况暂停相应验收并给出修复与复检条件：无动机运镜、空间跳变、比例错误、镜头抖动或主体失焦。

## 示例

《雨夜面馆重逢》E01-S003 竖屏机位草案。沿玻璃斜拍双人中景，画左林岚看右，画右周川看左。先试固定机位，检查玻璃反光是否盖住眼神、林岚右手伞是否被裁掉。若遮挡，先调机位角度并复核轴线。

## 交接

将相机位置和反光风险交 `film-lighting`，首尾构图交 `film-generation`，运动切点与可用余量交 `film-editing`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Cinematography

Specify scale, lens intent, height, movement, focus and screen axis. Check cuts against the previous exit and next entry. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
