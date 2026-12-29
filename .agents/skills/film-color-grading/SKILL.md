---
name: film-color-grading
description: "调色岗位技能：镜头色彩匹配、曝光修正、电影化色彩和输出色彩管理。用于镜头偏色、曝光跳变、风格和成片色彩管理。拍摄现场照明交灯光。 Color grading / Check source color space, exposure and white balance before matching shots."
---
# 调色

## 范围与输入

用于镜头偏色、曝光跳变、风格和成片色彩管理。拍摄现场照明交灯光。按任务取用已锁画视频、参考画面、摄影/灯光意图、输出目标。缺资料先给可逆方案，注明假设和缺口。

需要细化判断时读[进阶实务](../ai-film-studio/references/visual-craft.md)的变换与示波器，检查输入解释、重复输出变换与材质匹配。

## 执行流程

1. 核实源素材的色域、传递函数、数据范围、已套用的变换和交付目标。标签缺失先查摄影或导出记录，未知时只做可撤销测试，不凭观感指定输入变换。
2. 选择同场参考镜，先校基础曝光、白平衡和对比。用波形查亮暗层次，用 RGB 分量观察偏色，用矢量示波器和参考肤色交叉核对。工具不可用时只报目视观察。
3. 按相邻切点比较同一人物、材质和背景。区分光源导致的合理差异和无动机跳色。基础匹配后再做风格，避免重复叠加 LUT 或输出变换。
4. 同一显示条件下对照原片、调色版及重新导入的导出。连续回放检查闪烁、色带、肤色、压黑和高光剪切。色彩管理和示波器课程见 S1。

## 交付与验收

按需交调色方案、镜头匹配表、可复用参数、调色成片或操作说明。逐镜记录参考帧、输入依据、调整顺序及数值、观察条件、输出变换与复查结果。

遇到以下情况暂停相应验收并给出修复与复检条件：肤色漂移、过度滤镜、色彩闪烁、纹理丢失。

## 示例

《雨夜面馆重逢》匹配方案。比较 E01-S002 与 E01-S003 中同一盏店灯照到的区域。保留街冷店暖。若只有玻璃外的伞偏色，先检查反射和玻璃透色，避免全片降温使周川肤色失真。

## 交接

将输入和输出设置交 `film-editing`，参考帧、对比图和导出版本交 `film-quality-control`。

## 通用执行约束

- 只做本岗位，冲突交导演或制片，全流程由 `ai-film-studio` 协调。默认简体中文，未定规格标暂定。以最新批准稿为准，保留原件，修改另存版本。
- 仅用已授权素材和可用工具，免费优先。扣费、发布、覆盖原件各需明确授权。缺权限或工具仅交执行单，不虚报进度或验收。
- 注明 project_id、适用的 episode_id、版本、岗位、输入引用、状态和下一步。草稿 `draft`，待审 `ready`，受阻 `blocked`，未核 `unverified`。仅有明确批准或实际验收证据才标 `approved`。返工附镜号、时码、缺陷编号、等级、前后证据及复检结论。

## English · Color grading

Check source color space, exposure and white balance before matching shots. Preserve skin and verify the export on scopes where available. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
