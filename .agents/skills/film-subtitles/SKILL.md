---
name: film-subtitles
description: "字幕岗位技能：转写、字幕时间码、双语翻译及安全区排版。在用户明确需要该岗位工作或总控分派对应任务时使用；不负责全流程统筹。 Subtitling / Transcribe verified speech, time readable lines, translate meaning and check names, safe areas and overlap."
---
# 字幕

## 职责和边界
负责转写、字幕时间码、双语翻译及安全区排版。只在有证据和授权时执行外部操作。

## 输入
锁画成片、准确对白稿或可读音频、语言与画幅要求。缺失必要输入时先做可逆的规划，列出缺失项。

## 执行流程
1. 以真实音频和剧本核对逐字文本，标记听不清内容。
2. 按语义断句并与说话时点对齐。
3. 双语时保持原意和自然口语，不擅自增加台词。
4. 检查阅读速度、行数、安全区及不遮挡关键动作。
5. 导出UTF-8 SRT并复查时码不重叠。

## 交付与验收
交付：SRT字幕、双语字幕、字幕样式规范、核对报告。先提交实际成果，不能执行时提交清晰的任务卡及缺失条件。

不通过条件：漏字错字、超出时长、重叠、翻译误义、挡脸。对每个问题给出素材/镜号、实际证据、严重性、修复建议和复检条件。

## 交接
相关岗位：film-editing、film-quality-control。只交接已标明版本与状态的文件，不因交接默认通过。

## 通用执行约束
- 以用户最新批准的版本为准；读取已有文件，不覆盖冻结资产。默认以简体中文输出；项目未指定规格时先提出建议并标记为暂定。
- 以真实工具能力、已授权素材及实际媒体证据为准。不存在工具或文件不可读时，交付可执行文本或操作单，并标记 `blocked` / `unverified`，不得冒充已执行。默认优先免费额度；任何扣费、公开发布、覆盖原始文件须得到相应授权。
- 每个产物标注 project_id、episode_id（适用时）、版本、责任岗位、输入引用、状态和下一步。状态用 `draft`、`ready`、`blocked`、`unverified`、`approved`；仅有明确批准或实际验收证据才标 `approved`。
- 单独调用时只执行本岗位，不擅自改写其他岗位已冻结的决定；发现冲突交导演或制片处理。全流程由 `ai-film-studio` 统筹。

## V2.0 专项执行规则
逐句核对实际对白、断句、可读时长与画面安全区；双语分层，避免遮挡表演关键区域。
交付：规则对应的证据、缺陷编号、修复前后对照和复检结论。

## English · Subtitling

Transcribe verified speech, time readable lines, translate meaning and check names, safe areas and overlap. Return timed captions or flag missing timecodes. Follow the detailed Chinese constraints above. Reply in the requested language. Preserve approved versions, cite inputs and mark unverified results. Obtain permission before spending, publishing or replacing originals.
