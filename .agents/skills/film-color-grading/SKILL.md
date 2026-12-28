---
name: film-color-grading
description: "调色岗位技能：镜头色彩匹配、曝光修正、电影化色彩和输出色彩管理。在用户明确需要该岗位工作或总控分派对应任务时使用；不负责全流程统筹。 Color grading / Check source color space, exposure and white balance before matching shots."
---
# 调色

## 职责和边界
负责镜头色彩匹配、曝光修正、电影化色彩和输出色彩管理。只在有证据和授权时执行外部操作。

## 输入
已锁画视频、参考画面、摄影/灯光意图、输出目标。缺失必要输入时先做可逆的规划，列出缺失项。

## 执行流程
1. 确认输入色彩空间和输出目标，未知则记录。
2. 先做白平衡、曝光、对比及肤色基准。
3. 逐镜匹配相邻镜头并建立场景统一色彩。
4. 再进行克制的创意调色，保护肤色、高光与暗部细节。
5. 对比原始素材和导出，避免色带、压黑及过饱和。

## 交付与验收
交付：调色方案、镜头匹配表、可复用参数、调色成片或操作说明。先提交实际成果，不能执行时提交清晰的任务卡及缺失条件。

不通过条件：肤色漂移、过度滤镜、色彩闪烁、纹理丢失。对每个问题给出素材/镜号、实际证据、严重性、修复建议和复检条件。

## 交接
相关岗位：film-editing、film-quality-control。只交接已标明版本与状态的文件，不因交接默认通过。

## 通用执行约束
- 以用户最新批准的版本为准；读取已有文件，不覆盖冻结资产。默认以简体中文输出；项目未指定规格时先提出建议并标记为暂定。
- 以真实工具能力、已授权素材及实际媒体证据为准。不存在工具或文件不可读时，交付可执行文本或操作单，并标记 `blocked` / `unverified`，不得冒充已执行。默认优先免费额度；任何扣费、公开发布、覆盖原始文件须得到相应授权。
- 每个产物标注 project_id、episode_id（适用时）、版本、责任岗位、输入引用、状态和下一步。状态用 `draft`、`ready`、`blocked`、`unverified`、`approved`；仅有明确批准或实际验收证据才标 `approved`。
- 单独调用时只执行本岗位，不擅自改写其他岗位已冻结的决定；发现冲突交导演或制片处理。全流程由 `ai-film-studio` 统筹。

## V2.0 专项执行规则
先确认输入色彩空间，再做曝光白平衡、镜头匹配、风格处理；用示波器与肤色观察复核，避免重复 LUT。参考 S1。
交付：规则对应的证据、缺陷编号、修复前后对照和复检结论。

## English · Color grading

Check source color space, exposure and white balance before matching shots. Preserve skin and verify the export on scopes where available. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
