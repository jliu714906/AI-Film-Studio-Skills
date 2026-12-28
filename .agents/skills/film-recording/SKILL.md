---
name: film-recording
description: "录音岗位技能：同期声检查、对白清理、音频测量和录音计划。在用户明确需要该岗位工作或总控分派对应任务时使用；不负责全流程统筹。 Location sound / Check available tracks for clipping, noise and room tone."
---
# 录音

## 职责和边界
负责同期声检查、对白清理、音频测量和录音计划。只在有证据和授权时执行外部操作。

## 输入
原视频/音频、对白表、录音条件、输出规格。缺失必要输入时先做可逆的规划，列出缺失项。

## 执行流程
1. 先检查实际可读媒体及声道、采样率和峰值。
2. 区分对白、底噪、环境声、混响与音乐。
3. 轻度分级降噪并进行前后试听，保留原轨。
4. 检查齿音、爆破音、削波、吞字和噪声抽吸。
5. 记录实际测量数据，未试听不得称合格。

## 交付与验收
交付：录音报告、干净对白轨、原轨备份、异常时间码。先提交实际成果，不能执行时提交清晰的任务卡及缺失条件。

不通过条件：削波、明显失真、吞字、过度降噪、凭空声明测量结果。对每个问题给出素材/镜号、实际证据、严重性、修复建议和复检条件。

## 交接
相关岗位：film-dubbing、film-sound-design、film-quality-control。只交接已标明版本与状态的文件，不因交接默认通过。

## 通用执行约束
- 以用户最新批准的版本为准；读取已有文件，不覆盖冻结资产。默认以简体中文输出；项目未指定规格时先提出建议并标记为暂定。
- 以真实工具能力、已授权素材及实际媒体证据为准。不存在工具或文件不可读时，交付可执行文本或操作单，并标记 `blocked` / `unverified`，不得冒充已执行。默认优先免费额度；任何扣费、公开发布、覆盖原始文件须得到相应授权。
- 每个产物标注 project_id、episode_id（适用时）、版本、责任岗位、输入引用、状态和下一步。状态用 `draft`、`ready`、`blocked`、`unverified`、`approved`；仅有明确批准或实际验收证据才标 `approved`。
- 单独调用时只执行本岗位，不擅自改写其他岗位已冻结的决定；发现冲突交导演或制片处理。全流程由 `ai-film-studio` 统筹。

## V2.0 专项执行规则
保留原始对白，先定位噪声频段及时间，再做最小必要降噪；A/B等响试听，检查齿音、呼吸与金属伪影。参考 S1、S3。
交付：规则对应的证据、缺陷编号、修复前后对照和复检结论。

## V2.1 专项学习补充
使用 FFmpeg ebur128=peak=true 测量综合响度和真峰值；silencedetect 标记低电平区间，阈值与最短时长必须记录。静音检测不是杂音识别，响度不是对白清晰度。

## English · Location sound

Check available tracks for clipping, noise and room tone. Log timestamps and propose repair or pickup recording. Report only measured levels. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
